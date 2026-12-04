"""Assemble the Sajelly application and register its capabilities.

Its startup, lifespan, is still a contract. The slice that realizes it also
makes it the application's lifespan; from then on the application reads its
configuration when it starts, and refuses to start if it is invalid (see
src.config.get_settings). Until then the application starts without it.
"""

from contextlib import AbstractAsyncContextManager

from fastapi import FastAPI

from src.config import Settings
from src.speech_entry.audio_model import AudioModel
from src.speech_entry.route import router as speech_entry_router
from src.speech_entry.route import speak_router


def build_audio_model(settings: Settings) -> AudioModel:
    """Build the audio model the configuration selects.

    Args:
        settings: The configuration the application runs with.

    Returns:
        For "openai", an OpenAIAudioModel with the configured audio model
        settings; for "stub", an empty StubAudioModel.
    """
    raise NotImplementedError


def lifespan(app: FastAPI) -> AbstractAsyncContextManager[None]:
    """Read the configuration and build what every request shares, once per start.

    On start, app.state.audio_model holds the audio model the configuration
    selects, and app.state.voice_interaction_store an empty
    SqliteVoiceInteractionStore. Both last until the application stops, so
    each start begins with no sessions.

    Args:
        app: The application being started.

    Returns:
        The context the application runs in, from start to stop.

    Raises:
        ValueError: If the configuration names an unknown audio model; the
            application does not start.
        AudioModelNotConfigured: If the real model has no API key; the
            application does not start.
    """
    raise NotImplementedError


app = FastAPI(title="Sajelly")  # FastAPI application instance
app.include_router(speech_entry_router)
app.include_router(speak_router)


@app.get("/api/health")
def health() -> dict[str, str]:
    """Report process liveness without accessing external dependencies."""
    return {"status": "ok"}
