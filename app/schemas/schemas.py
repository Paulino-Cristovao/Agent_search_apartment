"""Pydantic models for ApartmentFinder listings and search parameters."""

from typing import Optional
from pydantic import BaseModel, Field


class Listing(BaseModel):
    """A rental apartment listing."""

    id: int
    title: str
    city: str
    arrondissement: Optional[str] = None
    price: int = Field(..., description="Monthly rent in euros")
    surface: int = Field(..., description="Surface area in m²")
    rooms: int = Field(..., ge=1, description="Number of rooms")
    description: str
    image_url: str
    source: str = Field(default="ApartmentFinder", description="Listing source")
    url: Optional[str] = Field(default=None, description="Direct link to listing")
    furnished: bool = False
    metro: Optional[str] = None
    tags: list[str] = Field(default_factory=list)


class SearchParams(BaseModel):
    """Search query parameters."""

    city: Optional[str] = None
    max_price: int = Field(default=800, ge=100, le=5000)
    min_rooms: int = Field(default=1, ge=1, le=10)
    min_surface: int = Field(default=0, ge=0, le=200)
    furnished: Optional[bool] = None
    sort_by: str = Field(default="price", pattern="^(price|surface|city)$")


class DeepLink(BaseModel):
    """A deep link to an external rental site."""

    site_name: str
    url: str
    logo_emoji: str
    color: str  # Tailwind color class for badge


class AgentResult(BaseModel):
    """Results from a single source agent."""

    listings: list[Listing]
    source: str
    success: bool
    error: Optional[str] = None
    duration_ms: int


class OrchestratorResponse(BaseModel):
    """Combined response from the orchestrator."""

    results: list[Listing]
    count: int
    summary: str
    sources: dict[str, dict]
    affiliate_ctas: list[dict] = Field(default_factory=list)
