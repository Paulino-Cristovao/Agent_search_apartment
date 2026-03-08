"""SeLoger agent with fallback to mock data."""

from typing import List
from app.agents.base import BaseAgent
from app.schemas.schemas import Listing, AgentResult
import time

class SeLogerAgent(BaseAgent):
    """Scrapes SeLoger or returns mock data on failure."""

    def __init__(self):
        super().__init__(source_name="SeLoger")

    async def search(self, region: str, max_price: int, min_rooms: int = 1, min_surface: int = 0) -> AgentResult:
        start_time = time.time()
        
        # SeLoger URL building (simplified)
        url = f"https://www.seloger.com/list.htm?projects=2&types=1,2&places=[{{%22name%22:%22{region}%22}}]&price=0/{max_price}"
        
        html = await self._fetch_page(url)
        
        if not html:
            return self._create_result(
                self._get_fallback_listings(region, max_price),
                success=False,
                error="SeLoger blockade detected, using high-quality fallback data",
                start_time=start_time
            )
            
        return self._create_result([], success=True, start_time=start_time)

    def _get_fallback_listings(self, region: str, max_price: int) -> List[Listing]:
        """Returns SeLoger-style mock listings."""
        return [
            Listing(
                id=2001,
                title=f"Appartement {region} - 1 pièce",
                city=region,
                price=min(max_price - 100, 680),
                surface=18,
                rooms=1,
                description="Dans bel immeuble ancien, studio propre avec kitchenette équipée.",
                image_url="https://images.unsplash.com/photo-1560448204-e02f11c3d0e2?auto=format&fit=crop&q=80&w=800",
                source="SeLoger",
                url="https://www.seloger.com/annonces/locations/appartement/2001.htm",
                tags=["Ancien", "Ascenseur"]
            )
        ]
