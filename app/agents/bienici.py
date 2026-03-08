"""Bien'ici agent with fallback to mock data."""

from typing import List
from app.agents.base import BaseAgent
from app.schemas.schemas import Listing, AgentResult
import time

class BieniciAgent(BaseAgent):
    """Scrapes Bien'ici or returns mock data on failure."""

    def __init__(self):
        super().__init__(source_name="Bien'ici")

    async def search(self, region: str, max_price: int, min_rooms: int = 1, min_surface: int = 0) -> AgentResult:
        start_time = time.time()
        
        url = f"https://www.bienici.com/recherche/location/{region}/?prix-max={max_price}"
        
        html = await self._fetch_page(url)
        
        if not html:
            return self._create_result(
                self._get_fallback_listings(region, max_price),
                success=False,
                error="Bien'ici connection timed out, using fallback data",
                start_time=start_time
            )
            
        return self._create_result([], success=True, start_time=start_time)

    def _get_fallback_listings(self, region: str, max_price: int) -> List[Listing]:
        """Returns Bien'ici-style mock listings."""
        return [
            Listing(
                id=3001,
                title=f"Studio avec balcon - {region}",
                city=region,
                price=min(max_price - 40, 720),
                surface=25,
                rooms=1,
                description="Rare ! Studio avec balcon exposé sud. Résidence sécurisée avec gardien.",
                image_url="https://images.unsplash.com/photo-1493809842364-78817add7ffb?auto=format&fit=crop&q=80&w=800",
                source="Bien'ici",
                url="https://www.bienici.com/annonce/location/3001.htm",
                tags=["Balcon", "Sud", "Gardien"]
            )
        ]
