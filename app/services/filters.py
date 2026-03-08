"""Filter and sort logic for apartment listings."""

from typing import Optional
from app.schemas.schemas import Listing


def filter_listings(
    listings: list[Listing],
    city: Optional[str] = None,
    max_price: int = 800,
    min_rooms: int = 1,
    min_surface: int = 0,
    furnished: Optional[bool] = None,
) -> list[Listing]:
    """Filter listings by criteria."""
    results = listings

    if city and city != "Toutes les villes":
        results = [l for l in results if l.city.lower() == city.lower()]

    results = [l for l in results if l.price <= max_price]
    results = [l for l in results if l.rooms >= min_rooms]
    results = [l for l in results if l.surface >= min_surface]

    if furnished is not None:
        results = [l for l in results if l.furnished == furnished]

    return results


def sort_listings(
    listings: list[Listing],
    sort_by: str = "price",
) -> list[Listing]:
    """Sort listings by a given field."""
    if sort_by == "price":
        return sorted(listings, key=lambda l: l.price)
    elif sort_by == "surface":
        return sorted(listings, key=lambda l: l.surface, reverse=True)
    elif sort_by == "city":
        return sorted(listings, key=lambda l: l.city)
    return listings
