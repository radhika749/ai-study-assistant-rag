"""FastAPI application entry point."""

from fastapi import FastAPI

from .config import get_settings

settings = get_settings()
app = FastAPI(title=settings.application_name)


@app.get("/health")
def health_check() -> dict[str, str]:
    """Return a simple status response to indicate that the API is available."""
    return {"status": "ok"}
