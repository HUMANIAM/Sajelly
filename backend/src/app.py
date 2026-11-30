"""Assemble the Sajelly application and register its capabilities."""

from fastapi import FastAPI

app = FastAPI(title="Sajelly")  # FastAPI application instance


@app.get("/api/health")
def health() -> dict[str, str]:
    """Report process liveness without accessing external dependencies."""
    return {"status": "ok"}
