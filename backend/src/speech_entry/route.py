"""HTTP endpoints for starting, correcting and speaking sale drafts by voice."""

from typing import Annotated, ClassVar, Protocol
from uuid import UUID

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
    CorrectDraftRequest,
    DraftResponse,
    SpeakRequest,
    StartDraftRequest,
)
from src.speech_entry.service import VoiceInteractionService
from src.speech_entry.voice_interaction_store import (
    RequestCancelled,
    StaleRevision,
    VoiceInteractionNotFound,
)

router = APIRouter(prefix="/api/sales/speech-entry", tags=["speech-entry"])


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


# The HTTP status that answers each speech-entry failure.
FAILURE_STATUSES: dict[type[Exception], int] = {
    RecordingTooLarge: 413,
    UnsupportedRecording: 415,
    RecordingTooLong: 422,
    VoiceInteractionNotFound: 404,
    StaleRevision: 409,
    AudioModelError: 502,
    RequestCancelled: 499,  # Client Closed Request, as for a cancelled call.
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
CorrectForm = Annotated[CorrectDraftRequest, Form()]


@router.post("/drafts")
async def start_draft(
    audio: Recording, form: StartForm, service: Service
) -> DraftResponse:
    """Start a voice interaction session with its first recording.

    Args:
        audio: The WebM recording.
        form: The recording's language, the draft's currency, and the id to
            cancel this request by.
        service: The voice interaction service.

    Returns:
        The new draft and the model's reply.
    """
    raise NotImplementedError


@router.post("/drafts/{draft_id}/correct")
async def correct_draft(
    draft_id: str,
    audio: Recording,
    form: CorrectForm,
    service: Service,
) -> DraftResponse:
    """Correct a draft with a spoken correction.

    Args:
        draft_id: The draft to correct.
        audio: The WebM recording of the correction.
        form: The draft's latest revision, the correction's language, and the
            id to cancel this request by.
        service: The voice interaction service.

    Returns:
        The draft's latest revision and the model's reply.
    """
    raise NotImplementedError


@router.post(
    "/drafts/{draft_id}/speak",
    response_class=Response,
    responses={200: {"content": {"audio/mpeg": {}}}},
)
async def speak_draft(draft_id: str, body: SpeakRequest, service: Service) -> Response:
    """Speak the model's reply about a draft.

    Args:
        draft_id: The draft whose reply to speak.
        body: The revision the user is looking at.
        service: The voice interaction service.

    Returns:
        The spoken summary as audio/mpeg.
    """
    raise NotImplementedError


@router.delete("/requests/{request_id}", status_code=204)
async def cancel_request(request_id: UUID, service: Service) -> None:
    """Cancel a request to start or correct a draft.

    The request leaves no change, whether it is still running or already
    saved. The answer is 204 for a running, finished or unknown request, so
    repeating a cancel is safe.

    Args:
        request_id: The id the client gave the request.
        service: The voice interaction service.
    """
    raise NotImplementedError


def add_failure_responses(app: FastAPI) -> None:
    """Answer each speech-entry failure with its status and a FailureResponse.

    Each failure gets its status from FAILURE_STATUSES; a request that fails
    validation is a MalformedRequest and gets 400. The body carries the
    failure's code and context, and its description in the first supported
    language the request's Accept-Language names, or in DEFAULT_LANGUAGE.

    Args:
        app: The application to configure.
    """
    raise NotImplementedError
