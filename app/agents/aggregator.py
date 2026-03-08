"""Aggregator agent for combining and deduplicating results."""

import os
from typing import List
from app.schemas.schemas import Listing, AgentResult
from openai import OpenAI
import httpx
import asyncio
from dotenv import load_dotenv

load_dotenv()

class AggregatorAgent:
    """Combines results from multiple agents and removes duplicates."""

    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = "gpt-4o-mini"

    async def combine(self, all_agent_results: List[AgentResult], max_price: int, region: str) -> List[Listing]:
        """Combine, filter, verify links, check for scams, and deduplicate results."""
        all_listings = []
        for res in all_agent_results:
            all_listings.extend(res.listings)
            
        # 1. Basic filtering (Safety check)
        filtered = [
            listing for listing in all_listings 
            if listing.price <= max_price + 50  # Allow a small margin for heuristic matches
            and (region.lower() in listing.city.lower() or region.lower() in listing.title.lower())
        ]
        
        if not filtered:
            return []
            
        # 2. Heuristic Deduplication (Quick pass)
        unique_listings = self._heuristic_dedup(filtered)
        
        # 3. Verify Links Reachability
        verified_listings = await self._verify_links(unique_listings)
        
        # 4. LLM Scam Detection (to filter out "too good to be true" listings)
        if len(verified_listings) > 0:
            safe_listings = self._llm_scam_check(verified_listings)
        else:
            safe_listings = []
            
        # 5. Final Sort
        return sorted(safe_listings, key=lambda listing: listing.price)

    def _heuristic_dedup(self, listings: List[Listing]) -> List[Listing]:
        """Simple deduplication based on price and normalized title."""
        seen = set()
        unique = []
        for listing in listings:
            # Key: normalized city + price + first 15 chars of title
            key = f"{listing.city.lower()}_{listing.price}_{listing.title.lower()[:15]}"
            if key not in seen:
                seen.add(key)
                unique.append(listing)
        return unique

    async def _verify_links(self, listings: List[Listing]) -> List[Listing]:
        """Verify that the listing URLs are reachable (not 404) using httpx."""
        async def check_url(client: httpx.AsyncClient, listing: Listing) -> bool:
            if not listing.url:
                return True  # If no URL, we can't verify it, assume mock data is valid
            try:
                # Use HEAD request to save bandwidth
                response = await client.head(listing.url, timeout=5.0, follow_redirects=True)
                # 404 indicates the link is explicitly dead. Real estate sites might return 403 to bots, which we accept.
                if response.status_code == 404:
                    return False
                return True
            except Exception:
                # Connection error or timeout implies dead link
                return False

        async with httpx.AsyncClient() as client:
            tasks = [check_url(client, listing) for listing in listings]
            results = await asyncio.gather(*tasks)
            
        return [listing for listing, is_valid in zip(listings, results) if is_valid]

    def _llm_scam_check(self, listings: List[Listing]) -> List[Listing]:
        """Uses LLM to evaluate listing content and drop likely scams."""
        if not listings:
            return []
            
        prompt = (
            "Voici une liste d'annonces immobilières. Identifie celles qui sont manifestement de "
            "fausses annonces ou des arnaques (par exemple: prix ridiculement bas pour la surface et la ville "
            "comme 50m² à Paris pour 400€, ou des descriptions très suspectes). "
            "Réponds SEULEMENT avec une liste des IDs des annonces qui sont des arnaques, séparés par des virgules. "
            "Si aucune n'est une arnaque, réponds 'AUCUNE'.\n\n"
        )
        
        for listing in listings:
            prompt += f"ID: {listing.id} | Ville: {listing.city} | Prix: {listing.price}€ | Surface: {listing.surface}m² | Desc: {listing.description}\n"
            
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=60
            )
            content = response.choices[0].message.content.strip().upper()
            if "AUCUNE" in content:
                return listings
                
            import re
            scam_ids = set()
            for match in re.finditer(r'\d+', content):
                scam_ids.add(int(match.group()))
                
            return [listing for listing in listings if listing.id not in scam_ids]
        except Exception as e:
            print(f"Scam detection LLM error: {e}")
            return listings
