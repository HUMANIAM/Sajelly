"""Sajelly's configuration, read once from the environment when it starts."""

from functools import lru_cache
from typing import Literal

from pydantic_settings import BaseSettings

from src.speech_entry.audio_model import AudioModelSettings


class AudioModelNotConfigured(Exception):
    """The real audio model is selected, but no API key is set.

    The server refuses to start: a misconfigured deployment is an operational
    failure, never an answer to a request.
    """


class Settings(BaseSettings):
    """The configuration Sajelly runs with.

    Attributes:
        SAJELLY_AUDIO_MODEL: "openai" for the real audio model, or "stub" for the
            scripted one, which answers only what is scripted.
        SAJELLY_AUDIO_MODEL_API_KEY: The key that authorizes calls to the real
            model's provider; empty when none is set.
        SAJELLY_AUDIO_MODEL_NAME: The provider's model name; empty for the audio
            model's default.
        SAJELLY_AUDIO_MODEL_VOICE: The voice the model speaks with; empty for the
            audio model's default.
    """

    SAJELLY_AUDIO_MODEL: Literal["openai", "stub"] = "openai"
    SAJELLY_AUDIO_MODEL_API_KEY: str = ""
    SAJELLY_AUDIO_MODEL_NAME: str = ""
    SAJELLY_AUDIO_MODEL_VOICE: str = ""

    @property
    def audio_model_settings(self) -> AudioModelSettings:
        """The settings the real audio model is constructed with."""
        raise NotImplementedError


@lru_cache
def get_settings() -> Settings:
    """Read and check the configuration, once per process.

    The application calls it when it starts, so an invalid configuration stops
    the server before any request. Later calls return the same configuration.

    Returns:
        The configuration read from the environment.

    Raises:
        ValueError: If SAJELLY_AUDIO_MODEL is neither "openai" nor "stub".
        AudioModelNotConfigured: If the real model is selected and
            SAJELLY_AUDIO_MODEL_API_KEY is not set.
    """
    raise NotImplementedError
