"""Agent that provides mock data from the existing listings service."""

from typing import List
from app.agents.base import BaseAgent
from app.schemas.schemas import Listing, AgentResult
from app.services.listings import get_mock_listings
from app.services.filters import filter_listings
import time

class MockDataAgent(BaseAgent):
    """Guaranteed fallback agent using curated mock data."""

    def __init__(self):
        super().__init__(source_name="ApartmentFinder")
        self.all_mock_listings = get_mock_listings()

    async def search(self, region: str, max_price: int, min_rooms: int = 1, min_surface: int = 0) -> AgentResult:
        start_time = time.time()
        
        # Reuse existing filter logic
        results = filter_listings(
            self.all_mock_listings,
            city=region,
            max_price=max_price,
            min_rooms=min_rooms,
            min_surface=min_surface
        )
        
        return self._create_result(results, success=True, start_time=start_time)

    def _get_fallback_listings(self, region: str, max_price: int) -> List[Listing]:
        # For this agent, search() always succeeds, but we implement it for completeness
        return []
