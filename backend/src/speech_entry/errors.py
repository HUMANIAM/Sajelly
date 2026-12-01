"""Why a speech-entry request could not be completed."""

from dataclasses import dataclass


@dataclass(eq=False)
class RecordingTooLarge(Exception):
    """The recording is larger than 25,000,000 bytes.

    Attributes:
        size_bytes: The recording's size in bytes.
    """

    size_bytes: int


class UnsupportedRecording(Exception):
    """The recording is not decodable WebM audio, or it is empty."""


@dataclass(eq=False)
class RecordingTooLong(Exception):
    """The decoded recording is longer than 240 seconds.

    Attributes:
        duration_seconds: The decoded recording's length in seconds.
    """

    duration_seconds: float


class ProposalNotFound(Exception):
    """No proposal with that id is in the store."""


class StaleRevision(Exception):
    """The revision given is not the proposal's current revision."""


class AudioModelNotConfigured(Exception):
    """The real audio model is selected, but no API key is set.

    The server refuses to start: a misconfigured deployment is an operational
    failure, never an answer to a request.
    """
