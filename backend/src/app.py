"""Assemble the Sajelly application and register its capabilities.

The application reads its configuration when it starts, and refuses to start
if it is invalid (see src.config.get_settings).
"""

from fastapi import FastAPI

from src.speech_entry.route import router as speech_entry_router

app = FastAPI(title="Sajelly")  # FastAPI application instance
app.include_router(speech_entry_router)


@app.get("/api/health")
def health() -> dict[str, str]:
    """Report process liveness without accessing external dependencies."""
    return {"status": "ok"}
