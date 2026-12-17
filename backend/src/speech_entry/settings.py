"""Which audio model speech entry uses, read from the environment."""

from dataclasses import dataclass
from typing import Literal, Self


@dataclass(frozen=True)
class AudioModelSettings:
    """The audio model to use and how to reach it.

    Attributes:
        kind: "openai" for the real model, or "fake" for the scripted one.
        api_key: The OpenAI API key; empty when none is set.
        model: The OpenAI model name.
        voice: The voice the model speaks with.
    """

    kind: Literal["openai", "fake"]
    api_key: str
    model: str
    voice: str

    @classmethod
    def from_environment(cls) -> Self:
        """Read the settings from the environment.

        Reads SAJELLY_AUDIO_MODEL ("openai" by default, or "fake"),
        OPENAI_API_KEY, SAJELLY_OPENAI_MODEL ("gpt-audio-1.5" by default) and
        SAJELLY_OPENAI_VOICE ("coral" by default).

        Returns:
            The settings for this process.

        Raises:
            ValueError: If SAJELLY_AUDIO_MODEL is neither "openai" nor "fake".
            AudioModelNotConfigured: If the real model is selected and
                OPENAI_API_KEY is not set.
        """
        raise NotImplementedError
