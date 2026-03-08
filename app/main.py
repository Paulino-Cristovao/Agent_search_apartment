"""ApartmentFinder — FastAPI application for French rental search."""
from pathlib import Path
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.core.config import get_settings
from app.api import routes
from app.views import pages

# ── App setup ────────────────────────────────────────────────
BASE_DIR = Path(__file__).resolve().parent
settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    description="Search apartments to rent in Île-de-France",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# ── Route inclusion ──────────────────────────────────────────
app.include_router(pages.router)
app.include_router(routes.router)
