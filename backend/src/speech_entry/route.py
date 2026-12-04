"""HTTP endpoints for drafting a sale through a voice interaction session."""

from typing import Annotated

from fastapi import APIRouter, Depends, FastAPI, Form, Request, Response

from src.speech_entry.audio_model import AudioModel, AudioModelError
from src.speech_entry.errors import SajellyError
from src.speech_entry.media import (
    RecordingTooLarge,
    UnsupportedRecording,
)
from src.speech_entry.schema import (
    SajellyRequestValidationError,
    SaleDraftCorrectionCancelRequest,
    SaleDraftCorrectionRequest,
    SaleDraftCorrectionResponse,
    SaleDraftRequest,
    SaleDraftResponse,
    SaleSpeakRequest,
)
from src.speech_entry.service import VoiceInteractionService
from src.speech_entry.voice_interaction_store import (
    CorrectionCancelled,
    NoOngoingCorrection,
    OngoingCorrection,
    VoiceInteractionNotFound,
    VoiceInteractionStore,
)

router = APIRouter(prefix="/api/sales/voice-interaction", tags=["voice-interaction"])
speak_router = APIRouter(prefix="/api/sales", tags=["speak"])

# The HTTP status that answers each voice-interaction failure.
FAILURE_STATUSES: dict[type[SajellyError], int] = {
    SajellyRequestValidationError: 400,
    RecordingTooLarge: 413,
    UnsupportedRecording: 415,
    VoiceInteractionNotFound: 404,
    OngoingCorrection: 409,
    NoOngoingCorrection: 409,
    AudioModelError: 502,
    CorrectionCancelled: 499,  # Client Closed Request.
}


def get_audio_model(request: Request) -> AudioModel:
    """Provide the audio model the application built when it started.

    Args:
        request: The request, whose application holds the audio model.

    Returns:
        The application's audio model.
    """
    raise NotImplementedError


AudioModelDep = Annotated[
    AudioModel,
    Depends(get_audio_model),
]


def get_voice_interaction_store(request: Request) -> VoiceInteractionStore:
    """Provide the store the application built when it started.

    Args:
        request: The request, whose application holds the store.

    Returns:
        The application's one store, shared by every request.
    """
    raise NotImplementedError


VoiceInteractionStoreDep = Annotated[
    VoiceInteractionStore,
    Depends(get_voice_interaction_store),
]


def get_voice_interaction_service(
    audio_model: AudioModelDep,
    voice_interaction_store: VoiceInteractionStoreDep,
) -> VoiceInteractionService:
    """Provide the voice interaction service for a request.

    Args:
        audio_model: The application's audio model.
        voice_interaction_store: The application's store.

    Returns:
        The service over both.
    """
    raise NotImplementedError


VoiceInteractionServiceDep = Annotated[
    VoiceInteractionService,
    Depends(get_voice_interaction_service),
]


SaleDraftForm = Annotated[SaleDraftRequest, Form()]

SaleDraftCorrectionForm = Annotated[SaleDraftCorrectionRequest, Form()]


@router.post("/draft")
async def start_draft(
    form: SaleDraftForm,
    service: VoiceInteractionServiceDep,
) -> SaleDraftResponse:
    """Start a voice interaction session with its first recording.

    Args:
        form: The recording, and its language and currency.
        service: The voice interaction service.

    Returns:
        The session's first turn: the draft and the model's reply.
    """
    raise NotImplementedError


@router.post("/draft/correction")
async def correct_draft(
    form: SaleDraftCorrectionForm,
    service: VoiceInteractionServiceDep,
) -> SaleDraftCorrectionResponse:
    """Correct the session's latest draft with a spoken correction.

    Args:
        form: The session, the recording, and its language and currency.
        service: The voice interaction service.

    Returns:
        The session's new turn: the corrected draft and the model's reply.
    """
    raise NotImplementedError


@router.post("/draft/correction/cancel", status_code=204)
async def cancel_correction(
    body: SaleDraftCorrectionCancelRequest,
    service: VoiceInteractionServiceDep,
) -> None:
    """Cancel the session's ongoing correction without changing its draft.

    Args:
        body: The session whose correction is cancelled.
        service: The voice interaction service.

    Raises:
        NoOngoingCorrection: When the session has no ongoing correction.
    """
    raise NotImplementedError


@speak_router.post(
    "/speak",
    response_class=Response,
    responses={200: {"content": {"audio/mpeg": {}}}},
)
async def speak(
    body: SaleSpeakRequest,
    service: VoiceInteractionServiceDep,
) -> Response:
    """Speak a report aloud.

    Args:
        body: The report to speak.
        service: The voice interaction service.

    Returns:
        The spoken report as audio/mpeg.
    """
    raise NotImplementedError


def add_failure_responses(app: FastAPI) -> None:
    """Register HTTP responses for voice-interaction failures.

    Each SajellyError is mapped to its HTTP status and FailureResponse.

    Request validation failures occurring before model validation are
    translated into SajellyRequestValidationError.

    Failure responses contain the failure's code, context and description
    in the first supported language requested through Accept-Language,
    falling back to DEFAULT_LANGUAGE.

    Args:
        app: The application to configure.
    """
    raise NotImplementedError
