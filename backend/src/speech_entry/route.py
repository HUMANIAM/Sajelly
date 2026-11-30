"""HTTP endpoints for creating, correcting and speaking proposals."""

from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, File, Form, Response, UploadFile

from src.speech_entry.audio_model import AudioModel, AudioModelError
from src.speech_entry.errors import (
    AudioModelNotConfigured,
    ProposalNotFound,
    RecordingTooLarge,
    RecordingTooLong,
    StaleRevision,
    UnsupportedRecording,
)
from src.speech_entry.fake_audio_model import FakeAudioModel
from src.speech_entry.openai_audio_model import OpenAIAudioModel
from src.speech_entry.schema import ProposalResponse, SpeakRequest
from src.speech_entry.service import ProposalService
from src.speech_entry.settings import AudioModelSettings

router = APIRouter(prefix="/api/speech-entry/proposals", tags=["speech-entry"])

# The HTTP status that answers each speech-entry failure.
FAILURE_STATUSES: dict[type[Exception], int] = {
    RecordingTooLarge: 413,
    UnsupportedRecording: 415,
    RecordingTooLong: 422,
    ProposalNotFound: 404,
    StaleRevision: 409,
    AudioModelNotConfigured: 503,
    AudioModelError: 502,
}

Settings = Annotated[AudioModelSettings, Depends(AudioModelSettings.from_environment)]


def audio_model(settings: Settings) -> FakeAudioModel | OpenAIAudioModel:
    """Choose the audio model the settings name.

    Args:
        settings: The audio model settings read from the environment.

    Returns:
        The scripted sample model for "fake"; the OpenAI model otherwise.

    Raises:
        AudioModelNotConfigured: If the real model is selected without an API key.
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


@router.post("")
async def create_proposal(audio: Recording, service: Service) -> ProposalResponse:
    """Create a proposal from a recording.

    Args:
        audio: The WebM recording.
        service: The proposal service.

    Returns:
        The new proposal and its summary.
    """
    raise NotImplementedError


@router.post("/{proposal_id}/corrections")
async def correct_proposal(
    proposal_id: str,
    audio: Recording,
    base_revision: Annotated[int, Form(ge=1)],
    service: Service,
) -> ProposalResponse:
    """Correct a proposal with a spoken correction.

    Args:
        proposal_id: The proposal to correct.
        audio: The WebM recording of the correction.
        base_revision: The revision the user is looking at.
        service: The proposal service.

    Returns:
        The proposal's current revision and its summary.
    """
    raise NotImplementedError


@router.post(
    "/{proposal_id}/speak",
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


def add_failure_responses(app: FastAPI) -> None:
    """Answer each speech-entry failure with its status and a message for the user.

    Each failure gets its status from FAILURE_STATUSES, and a malformed request
    gets 400. Each body is a FailureResponse whose detail comes from
    failure_message.

    Args:
        app: The application to configure.
    """
    raise NotImplementedError
