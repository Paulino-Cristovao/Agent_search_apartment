from fastapi import APIRouter, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from typing import Optional
from pathlib import Path

from app.agents.orchestrator import OrchestratorAgent
from app.services.filters import filter_listings, sort_listings
from app.services.listings import (
    IDF_CITIES,
    generate_deep_links,
    get_mock_listings,
)

router = APIRouter(tags=["pages"])

BASE_DIR = Path(__file__).resolve().parent.parent
templates = Jinja2Templates(directory=BASE_DIR / "templates")

# Pre-load mock data & agents
ALL_LISTINGS = get_mock_listings()
orchestrator = OrchestratorAgent()

@router.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page with search form and featured listings."""
    featured = sorted(ALL_LISTINGS, key=lambda listing: listing.price)[:6]
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "cities": IDF_CITIES,
            "featured": featured,
            "total_listings": len(ALL_LISTINGS),
        },
    )


@router.get("/search", response_class=HTMLResponse)
async def search(
    request: Request,
    city: Optional[str] = Query(default=None),
    max_price: int = Query(default=800, ge=100, le=5000),
    min_rooms: int = Query(default=1, ge=1, le=10),
    min_surface: int = Query(default=0, ge=0, le=200),
    furnished: Optional[str] = Query(default=None),
    sort_by: str = Query(default="price"),
    live: bool = Query(default=True),
):
    """Search results page."""
    # Handle live search via Orchestrator
    summary = None
    if live:
        region = city if city and city != "Toutes les villes" else "Île-de-France"
        orchestrator_res = await orchestrator.execute(
            region=region,
            max_price=max_price,
            min_rooms=min_rooms,
            min_surface=min_surface
        )
        results = orchestrator_res.results
        summary = orchestrator_res.summary
    else:
        # Standard mock data search
        furnished_bool = None
        if furnished == "true":
            furnished_bool = True
        elif furnished == "false":
            furnished_bool = False

        results = filter_listings(
            ALL_LISTINGS,
            city=city,
            max_price=max_price,
            min_rooms=min_rooms,
            min_surface=min_surface,
            furnished=furnished_bool,
        )
        results = sort_listings(results, sort_by=sort_by)

    deep_links = generate_deep_links(
        city=city or "",
        max_price=max_price,
        min_rooms=min_rooms,
        min_surface=min_surface,
    )

    return templates.TemplateResponse(
        "results.html",
        {
            "request": request,
            "listings": results,
            "cities": IDF_CITIES,
            "deep_links": deep_links,
            "total": len(results),
            "summary": summary,
            # Pass back search params for form state
            "search": {
                "city": city or "",
                "max_price": max_price,
                "min_rooms": min_rooms,
                "min_surface": min_surface,
                "furnished": furnished or "",
                "sort_by": sort_by,
                "live": live,
            },
        },
    )


@router.get("/politique-de-confidentialite", response_class=HTMLResponse)
async def privacy(request: Request):
    """Privacy policy page (RGPD)."""
    return templates.TemplateResponse("privacy.html", {"request": request})


@router.get("/mentions-legales", response_class=HTMLResponse)
async def mentions(request: Request):
    """Legal notices page (French law)."""
    return templates.TemplateResponse("mentions.html", {"request": request})


@router.get("/a-propos", response_class=HTMLResponse)
async def about(request: Request):
    """About page."""
    return templates.TemplateResponse("about.html", {"request": request})


@router.get("/contact", response_class=HTMLResponse)
async def contact(request: Request):
    """Contact page."""
    return templates.TemplateResponse("contact.html", {"request": request})


@router.get("/guide-location-ile-de-france", response_class=HTMLResponse)
async def guide(request: Request):
    """SEO guide article."""
    return templates.TemplateResponse("guide.html", {"request": request})
