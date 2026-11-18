"""Compose the Sajelly HTTP application."""

from fastapi import FastAPI

app = FastAPI(title="Sajelly")


@app.get("/api/health")
def health() -> dict[str, str]:
    """Report process liveness without accessing external dependencies."""
    return {"status": "ok"}
