"""HTTP endpoints for creating, correcting and speaking proposals, and cancelling."""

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
from src.speech_entry.proposal_store import (
    ProposalNotFound,
    RequestCancelled,
    StaleRevision,
)
from src.speech_entry.schema import (
    CorrectProposalRequest,
    CreateProposalRequest,
    ProposalResponse,
    SpeakRequest,
)
from src.speech_entry.service import ProposalService

router = APIRouter(prefix="/api/speech-entry", tags=["speech-entry"])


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
    ProposalNotFound: 404,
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


def proposal_service(model: Model) -> ProposalService:
    """Provide the proposal service for a request.

    Args:
        model: The audio model to use.

    Returns:
        The service, sharing one proposal store across requests.
    """
    raise NotImplementedError


Service = Annotated[ProposalService, Depends(proposal_service)]
Recording = Annotated[UploadFile, File(description="A WebM recording.")]
CreateForm = Annotated[CreateProposalRequest, Form()]
CorrectForm = Annotated[CorrectProposalRequest, Form()]


@router.post("/proposals")
async def create_proposal(
    audio: Recording, form: CreateForm, service: Service
) -> ProposalResponse:
    """Create a proposal from a recording.

    Args:
        audio: The WebM recording.
        form: The recording's language and currency, which the proposal keeps,
            and the id to cancel this request by.
        service: The proposal service.

    Returns:
        The new proposal and its summary.
    """
    raise NotImplementedError


@router.post("/proposals/{proposal_id}/corrections")
async def correct_proposal(
    proposal_id: str,
    audio: Recording,
    form: CorrectForm,
    service: Service,
) -> ProposalResponse:
    """Correct a proposal with a spoken correction.

    Args:
        proposal_id: The proposal to correct.
        audio: The WebM recording of the correction.
        form: The revision the user is looking at, and the id to cancel this
            request by.
        service: The proposal service.

    Returns:
        The proposal's current revision and its summary.
    """
    raise NotImplementedError


@router.post(
    "/proposals/{proposal_id}/speak",
    response_class=Response,
    responses={200: {"content": {"audio/mpeg": {}}}},
)
async def speak_proposal(
    proposal_id: str, body: SpeakRequest, service: Service
) -> Response:
    """Speak a proposal's summary.

    Args:
        proposal_id: The proposal whose summary to speak.
        body: The revision the user is looking at.
        service: The proposal service.

    Returns:
        The spoken summary as audio/mpeg.
    """
    raise NotImplementedError


@router.delete("/requests/{request_id}", status_code=204)
async def cancel_request(request_id: UUID, service: Service) -> None:
    """Cancel a request to create or correct a proposal.

    The request leaves no change, whether it is still running or already
    saved. The answer is 204 for a running, finished or unknown request, so
    repeating a cancel is safe.

    Args:
        request_id: The id the client gave the request.
        service: The proposal service.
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
