"""Assemble the Sajelly application and register its capabilities.

The application reads the audio-model settings when it starts, and refuses to
start if they are invalid (see AudioModelSettings.from_environment).
"""

from fastapi import FastAPI

from src.speech_entry.route import router as speech_entry_router

app = FastAPI(title="Sajelly")  # FastAPI application instance
app.include_router(speech_entry_router)


@app.get("/api/health")
def health() -> dict[str, str]:
    """Report process liveness without accessing external dependencies."""
    return {"status": "ok"}
