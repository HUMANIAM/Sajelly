"""HTTP endpoints for drafting a sale through a voice interaction session."""

from typing import Annotated, ClassVar, Protocol

from fastapi import APIRouter, Depends, FastAPI, File, Form, Response, UploadFile

from src.config import Settings, get_settings
from src.speech_entry.audio_model import AudioModel, AudioModelError
from src.speech_entry.fake_audio_model import FakeAudioModel
from src.speech_entry.media import (
    RecordingTooLarge,
    RecordingTooLong,
    UnsupportedRecording,
)
from src.speech_entry.openai_audio_model import OpenAIAudioModel
from src.speech_entry.schema import (
    CorrectionRequest,
    DraftResponse,
    DraftRevisionRequest,
    StartDraftRequest,
)
from src.speech_entry.service import VoiceInteractionService
from src.speech_entry.voice_interaction_store import (
    CorrectionCancelled,
    StaleRevision,
    VoiceInteractionNotFound,
)

router = APIRouter(prefix="/api/sales/voice-interaction", tags=["voice-interaction"])


class DescribedFailure(Protocol):
    """A failure that names itself and explains itself to the user."""

    code: ClassVar[str]

    @property
    def context(self) -> dict[str, int | float]:
        """The values its explanation uses, such as a size and its limit."""

    def describe(self, language: str) -> str:
        """Explain the failure to the user in a supported language."""


class MalformedRequest(Exception):
    """The request does not follow the HTTP contract: a field is missing or invalid.

    The client sent it, so the problem is ours, not the user's.
    """

    code: ClassVar[str] = "malformed_request"

    @property
    def context(self) -> dict[str, int | float]:
        """The details a client needs to explain the failure; none here."""
        raise NotImplementedError

    def describe(self, language: str) -> str:
        """Explain the failure to the user.

        Args:
            language: A supported language, such as "ar-EG".

        Returns:
            That the problem is ours, not the user's, and to try again later.
        """
        raise NotImplementedError


# The HTTP status that answers each voice-interaction failure.
FAILURE_STATUSES: dict[type[Exception], int] = {
    RecordingTooLarge: 413,
    UnsupportedRecording: 415,
    RecordingTooLong: 422,
    VoiceInteractionNotFound: 404,
    StaleRevision: 409,
    AudioModelError: 502,
    CorrectionCancelled: 499,  # Client Closed Request, as for a cancelled call.
}

Config = Annotated[Settings, Depends(get_settings)]


def audio_model(config: Config) -> FakeAudioModel | OpenAIAudioModel:
    """Choose the audio model the configuration names.

    Args:
        config: The configuration read when the application started.

    Returns:
        The scripted sample model for "fake"; otherwise the OpenAI model, with
        the configured audio model settings.
    """
    raise NotImplementedError


Model = Annotated[AudioModel, Depends(audio_model)]


def voice_interaction_service(model: Model) -> VoiceInteractionService:
    """Provide the voice interaction service for a request.

    Args:
        model: The audio model to use.

    Returns:
        The service, sharing one voice interaction store across requests.
    """
    raise NotImplementedError


Service = Annotated[VoiceInteractionService, Depends(voice_interaction_service)]
Recording = Annotated[UploadFile, File(description="A WebM recording.")]
StartForm = Annotated[StartDraftRequest, Form()]
CorrectionForm = Annotated[CorrectionRequest, Form()]


@router.post("/draft")
async def start_draft(
    audio: Recording, form: StartForm, service: Service
) -> DraftResponse:
    """Start a voice interaction session with its first recording.

    Args:
        audio: The WebM recording.
        form: The recording's language, and the currency the session keeps.
        service: The voice interaction service.

    Returns:
        The session's first turn: the draft and the model's reply.
    """
    raise NotImplementedError


@router.post("/draft/correction")
async def correct_draft(
    audio: Recording, form: CorrectionForm, service: Service
) -> DraftResponse:
    """Correct the draft under review with a spoken correction.

    Args:
        audio: The WebM recording of the correction.
        form: The session, its latest revision as the user saw it, and the
            correction's language.
        service: The voice interaction service.

    Returns:
        The session's new turn: the corrected draft and the model's reply.
    """
    raise NotImplementedError


@router.post("/draft/correction/cancel", status_code=204)
async def cancel_correction(body: DraftRevisionRequest, service: Service) -> None:
    """Cancel the correction made against a revision, in flight or already kept.

    The correction leaves no turn. The answer is 204 for an in-flight, kept or
    unknown correction, so repeating a cancel is safe.

    Args:
        body: The session, and the revision the correction was made against.
        service: The voice interaction service.
    """
    raise NotImplementedError


@router.post(
    "/draft/speak",
    response_class=Response,
    responses={200: {"content": {"audio/mpeg": {}}}},
)
async def speak_draft(body: DraftRevisionRequest, service: Service) -> Response:
    """Speak the model's latest reply about the draft.

    Args:
        body: The session, and its latest revision as the user saw it.
        service: The voice interaction service.

    Returns:
        The spoken reply as audio/mpeg.
    """
    raise NotImplementedError


def add_failure_responses(app: FastAPI) -> None:
    """Answer each voice-interaction failure with its status and a FailureResponse.

    Each failure gets its status from FAILURE_STATUSES; a request that fails
    validation is a MalformedRequest and gets 400. The body carries the
    failure's code and context, and its description in the first supported
    language the request's Accept-Language names, or in DEFAULT_LANGUAGE.

    Args:
        app: The application to configure.
    """
    raise NotImplementedError
