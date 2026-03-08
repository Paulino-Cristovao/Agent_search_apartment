from fastapi import APIRouter, Query
from typing import Optional
from app.schemas.schemas import OrchestratorResponse
from app.agents.orchestrator import OrchestratorAgent
from app.services.filters import filter_listings, sort_listings
from app.services.listings import get_mock_listings

router = APIRouter(prefix="/api", tags=["api"])

# Initialize agents and data
orchestrator = OrchestratorAgent()
ALL_LISTINGS = get_mock_listings()

@router.get("/search", response_model=OrchestratorResponse)
async def api_search(
    region: str = Query(..., description="Region or city name"),
    max_price: int = Query(default=800, ge=100, le=5000),
    min_rooms: int = Query(default=1, ge=1, le=10),
    min_surface: int = Query(default=0, ge=0, le=200),
):
    """API endpoint for multi-agent Orchestrator search."""
    return await orchestrator.execute(
        region=region,
        max_price=max_price,
        min_rooms=min_rooms,
        min_surface=min_surface
    )


@router.get("/listings")
async def api_listings(
    city: Optional[str] = Query(default=None),
    max_price: int = Query(default=800, ge=100, le=5000),
    min_rooms: int = Query(default=1, ge=1, le=10),
    min_surface: int = Query(default=0, ge=0, le=200),
    sort_by: str = Query(default="price"),
):
    """JSON API for listings (for future frontend or API consumers)."""
    results = filter_listings(
        ALL_LISTINGS,
        city=city,
        max_price=max_price,
        min_rooms=min_rooms,
        min_surface=min_surface,
    )
    results = sort_listings(results, sort_by=sort_by)
    return {"total": len(results), "listings": [listing.model_dump() for listing in results]}


@router.get("/summary")
async def api_summary(
    region: str = Query(..., description="Region or city name"),
    max_price: int = Query(default=800, ge=100, le=5000),
    min_rooms: int = Query(default=1, ge=1, le=10),
    min_surface: int = Query(default=0, ge=0, le=200),
):
    """API endpoint for asynchronous AI summary generation."""
    summary = await orchestrator.generate_summary(
        region=region,
        max_price=max_price,
        min_rooms=min_rooms,
        min_surface=min_surface
    )
    return {"summary": summary}

