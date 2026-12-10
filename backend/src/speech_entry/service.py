"""Turns recordings into proposal revisions and speaks their summaries.

The service holds Sajelly's rules for a recording (VOICE-005): its size, its
format and its audio. The audio decoder only decodes.
"""

import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar

from src.speech_entry.audio_decoder import (
    Container,
    DecodedDurationExceeded,
    UndecodableRecording,
    decode_to,
)
from src.speech_entry.audio_model import (
    MODEL_AUDIO_FORMAT,
    AudioInput,
    AudioModel,
    SpokenAudio,
)
from src.speech_entry.errors import SajellyError
from src.speech_entry.proposal import Proposal, ProposalStore

MAX_RECORDING_BYTES = 2_000_000
MAX_RECORDING_SECONDS = 180
SECONDS_PER_MINUTE = 60
BYTES_PER_MB = 1_000_000

# WebM and Matroska; the audio decoder names both MATROSKA, since WebM is a subset of it.
SUPPORTED_CONTAINERS = frozenset({Container.MATROSKA})


@dataclass(eq=False)
class EmptyRecording(SajellyError):
    """The recording is empty: it holds no bytes."""

    code: ClassVar[str] = "empty_recording"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "التسجيل فاضي. سجّل تاني من التطبيق.",
    }


@dataclass(eq=False)
class RecordingTooLarge(SajellyError):
    """The recording is larger than MAX_RECORDING_BYTES.

    Attributes:
        size_mb: The recording's size in megabytes, rounded up to one decimal,
            so it always shows more than the limit.
        limit_mb: The limit, MAX_RECORDING_BYTES, in megabytes.
    """

    code: ClassVar[str] = "recording_too_large"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": (
            "حجم التسجيل {size_mb} ميجا، والحد {limit_mb} ميجا. سجّل تاني وخليه أقصر."
        ),
    }
    size_mb: float
    limit_mb: float = MAX_RECORDING_BYTES / BYTES_PER_MB


@dataclass(eq=False)
class RecordingTooLong(SajellyError):
    """The recording exceeds the duration limit, expressed in minutes."""

    code: ClassVar[str] = "recording_too_long"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "التسجيل أطول من {limit_minutes} دقايق. سجّل تاني وخليه أقصر.",
    }
    limit_minutes: float


@dataclass(eq=False)
class UnsupportedRecording(SajellyError):
    """The recording is not decodable WebM or Matroska audio."""

    code: ClassVar[str] = "unsupported_recording"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
    }


def validate_recording(recording: bytes) -> AudioInput:
    """Check a recording against Sajelly's rules and return its audio for the model.

    The size is checked first, so an empty or oversized upload is never
    decoded: a recording holds 1 to MAX_RECORDING_BYTES bytes, inclusive. Then
    the audio decoder decodes it within MAX_RECORDING_SECONDS, and its
    container must be one of SUPPORTED_CONTAINERS.

    Args:
        recording: The submitted bytes, expected to be WebM audio.

    Returns:
        The recording's audio, as the WAV the model takes.

    Raises:
        EmptyRecording: If it is empty.
        RecordingTooLarge: If it is larger than MAX_RECORDING_BYTES.
        RecordingTooLong: If decoded audio exceeds MAX_RECORDING_SECONDS.
        UnsupportedRecording: If it is not decodable WebM or Matroska audio.
    """
    if not recording:
        raise EmptyRecording()
    if len(recording) > MAX_RECORDING_BYTES:
        size_mb = math.ceil(len(recording) * 10 / BYTES_PER_MB) / 10
        raise RecordingTooLarge(size_mb=size_mb)
    try:
        decoded = decode_to(recording, MODEL_AUDIO_FORMAT, MAX_RECORDING_SECONDS)
    except UndecodableRecording as error:
        raise UnsupportedRecording() from error
    except DecodedDurationExceeded as error:
        limit_minutes = MAX_RECORDING_SECONDS / SECONDS_PER_MINUTE
        raise RecordingTooLong(limit_minutes=limit_minutes) from error
    if decoded.container not in SUPPORTED_CONTAINERS:
        raise UnsupportedRecording()
    return AudioInput(wav=decoded.audio)


class ProposalService:
    """Creates, corrects and speaks proposals.

    It saves nothing durably: proposals live in the store it is given.
    """

    def __init__(self, model: AudioModel, store: ProposalStore) -> None:
        """Use a model and a store.

        Args:
            model: The audio model that understands recordings and speaks.
            store: Where proposals live.
        """
        raise NotImplementedError

    async def create(self, recording: bytes) -> Proposal:
        """Create a proposal from a recording.

        Args:
            recording: The submitted WebM recording.

        Returns:
            The new proposal at revision 1: the note the model understood, or an
            empty note whose summary is the model's question.

        Raises:
            EmptyRecording: If the recording is empty.
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            RecordingTooLong: If decoded audio exceeds MAX_RECORDING_SECONDS.
            UnsupportedRecording: If it is not decodable WebM or Matroska audio.
            AudioModelError: If the model cannot interpret it.
        """
        raise NotImplementedError

    async def correct(
        self, proposal_id: str, base_revision: int, recording: bytes
    ) -> Proposal:
        """Correct a proposal with a spoken correction.

        Args:
            proposal_id: The proposal to correct.
            base_revision: The revision the user is looking at.
            recording: The submitted WebM recording of the correction.

        Returns:
            The next revision when the note changed. Otherwise the same
            revision, whose summary is the model's latest summary or question.

        Raises:
            EmptyRecording: If the recording is empty.
            RecordingTooLarge: If the recording is larger than MAX_RECORDING_BYTES.
            RecordingTooLong: If decoded audio exceeds MAX_RECORDING_SECONDS.
            UnsupportedRecording: If it is not decodable WebM or Matroska audio.
            ProposalNotFound: If the proposal is not in the store.
            StaleRevision: If base_revision is not the current revision.
            AudioModelError: If the model cannot interpret the correction.
        """
        raise NotImplementedError

    async def speak(self, proposal_id: str, revision: int) -> SpokenAudio:
        """Speak a proposal's summary.

        Args:
            proposal_id: The proposal whose summary to speak.
            revision: The revision the user is looking at.

        Returns:
            The summary, spoken.

        Raises:
            ProposalNotFound: If the proposal is not in the store.
            StaleRevision: If revision is not the current revision.
            AudioModelError: If the model cannot produce the audio.
        """
        raise NotImplementedError
