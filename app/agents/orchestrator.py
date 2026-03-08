"""Orchestrator agent for managing the multi-agent search flow."""

import asyncio
import time
from typing import Dict, Any
from app.schemas.schemas import OrchestratorResponse
from app.agents.leboncoin import LeboncoinAgent
from app.agents.seloger import SeLogerAgent
from app.agents.bienici import BieniciAgent
from app.agents.mock import MockDataAgent
from app.agents.aggregator import AggregatorAgent
from app.agents.router import RouterAgent
from openai import AsyncOpenAI
from app.core.config import get_settings

settings = get_settings()

class OrchestratorAgent:
    """Orchestrates parallel search across multiple agents."""

    def __init__(self):
        self.agent_instances = {
            "LeboncoinAgent": LeboncoinAgent(),
            "SeLogerAgent": SeLogerAgent(),
            "BieniciAgent": BieniciAgent(),
            "MockDataAgent": MockDataAgent()
        }
        self.aggregator = AggregatorAgent()
        self.router = RouterAgent()
        self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        self.model = "gpt-4o-mini"
        self._cache: Dict[str, Dict[str, Any]] = {}

    def _get_cache_key(self, region: str, max_price: int, min_rooms: int, min_surface: int) -> str:
        return f"{region.lower().strip()}_{max_price}_{min_rooms}_{min_surface}"

    async def execute(self, region: str, max_price: int, min_rooms: int = 1, min_surface: int = 0) -> OrchestratorResponse:
        """Run selected agents in parallel, aggregate, and enhance results."""
        cache_key = self._get_cache_key(region, max_price, min_rooms, min_surface)
        
        # Check Cache (valid for 15 minutes)
        if cache_key in self._cache:
            cached_data = self._cache[cache_key]
            if time.time() - cached_data['timestamp'] < 900: # 15 min cache
                print(f"[CACHE HIT] Serving from cache for {cache_key}")
                # We return the response but possibly clear the summary, as summary will be fetched async.
                # Actually, if cached, we can return the cached summary too!
                return cached_data['response']

        # 1. AI Routing Dispatch
        selected_agent_names = await self.router.route(region, max_price, min_rooms, min_surface)
        print(f"[ROUTER] Selected agents: {selected_agent_names}")
        
        selected_agents = [self.agent_instances[name] for name in selected_agent_names if name in self.agent_instances]
        
        # 2. Parallel Dispatch
        tasks = [agent.search(region, max_price, min_rooms, min_surface) for agent in selected_agents]
        agent_results = await asyncio.gather(*tasks)
        
        # 3. Aggregation
        final_listings = await self.aggregator.combine(agent_results, max_price, region)
        
        # 4. Prepare Response Metadata (No Summary Generation Here anymore, handled async)
        sources_info = {res.source: {"success": res.success, "count": len(res.listings), "duration": res.duration_ms} for res in agent_results}
        
        response = OrchestratorResponse(
            results=final_listings,
            count=len(final_listings),
            summary="", # To be fetched asynchronously by the frontend
            sources=sources_info,
            affiliate_ctas=[]
        )
        
        # Save to cache
        self._cache[cache_key] = {
            'timestamp': time.time(),
            'response': response
        }
        
        return response

    async def generate_summary(self, region: str, max_price: int, min_rooms: int, min_surface: int) -> str:
        """Uses GPT-4o-mini to generate a concise, human-friendly summary asynchronously."""
        # Get listings from cache if available
        cache_key = self._get_cache_key(region, max_price, min_rooms, min_surface)
        listings = []
        if cache_key in self._cache:
            listings = self._cache[cache_key]['response'].results
            
        if not listings:
            return f"Franchement, pour {region} avec un budget de {max_price}€, c'est tendu. Aucune annonce trouvée, va falloir augmenter le budget ou viser plus loin !"
            
        listing_titles = [f"{listing.title} ({listing.price}€)" for listing in listings[:5]]
        prompt = (
            f"Tu es un agent immobilier parisien ultra-réaliste, cash et direct avec ses clients. "
            f"Le marché est en feu, donc quand c’est vraiment bien, tu le dis sans filtre. "
            f"\nRégion recherchée : {region} | Budget max : {max_price} €\n"
            f"Nombre de biens trouvés : {len(listings)}\n"
            f"Exemples concrets : {', '.join(listing_titles[:5])}\n\n"
            f"Donne-moi un retour ultra-court (1 phrase max), en langage parlé, comme si tu m’appelais en vocal. "
            f"Dis-moi si c’est une bonne affaire ou pas, et si je dois me bouger maintenant ou pas. "
            f"Sois cash, direct, et donne envie (ou pas) de sauter dessus."
        )
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=100
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"LLM Summary Error: {e}")
            return f"Écoute, on a trouvé {len(listings)} annonces. Les prix tournent autour de {listings[0].price}€, bouge-toi avant que ça parte !"
