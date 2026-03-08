"""Base class for all source agents."""

import abc
import time
import asyncio
import httpx
from typing import Optional, List
from app.schemas.schemas import Listing, AgentResult

class BaseAgent(abc.ABC):
    """Abstract base class for rental site agents."""

    def __init__(self, source_name: str):
        self.source_name = source_name
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8",
            "Accept-Language": "fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7",
        }

    @abc.abstractmethod
    async def search(self, region: str, max_price: int, min_rooms: int = 1, min_surface: int = 0) -> AgentResult:
        """Search for listings on the specific site."""
        pass

    async def _fetch_page(self, url: str) -> Optional[str]:
        """Fetch a page with retries and timeout."""
        async with httpx.AsyncClient(headers=self.headers, follow_redirects=True) as client:
            try:
                response = await client.get(url, timeout=10.0)
                if response.status_code == 200:
                    return response.text
                return None
            except Exception as e:
                print(f"Error fetching {url}: {e}")
                return None

    def _create_result(self, listings: List[Listing], success: bool, error: Optional[str] = None, start_time: float = 0.0) -> AgentResult:
        """Helper to create an AgentResult."""
        duration = int((time.time() - start_time) * 1000)
        return AgentResult(
            listings=listings,
            source=self.source_name,
            success=success,
            error=error,
            duration_ms=duration
        )

    @abc.abstractmethod
    def _get_fallback_listings(self, region: str, max_price: int) -> List[Listing]:
        """Return source-specific mock listings if scraping fails."""
        pass
