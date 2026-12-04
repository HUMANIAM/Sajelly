"""Audio in and out: a submitted recording, checked and decoded, and spoken audio."""

import io
import math
from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar, cast

import av
from av.audio.stream import AudioStream
from av.error import FFmpegError

from src.speech_entry.errors import SajellyError

MAX_RECORDING_BYTES = 2_000_000
BYTES_PER_MB = 1_000_000

# The WAV the audio model takes: its PCM codec, channel layout and sample rate.
MODEL_CODEC = "pcm_s16le"
MODEL_LAYOUT = "mono"
MODEL_SAMPLE_RATE = 24_000

# FFmpeg reads WebM, and Matroska which WebM is a subset of, with this demuxer.
WEBM_DEMUXER = "matroska,webm"


@dataclass(frozen=True)
class AudioInput:
    """WAV audio as the model takes it: MODEL_CODEC, MODEL_LAYOUT, MODEL_SAMPLE_RATE."""

    wav: bytes


@dataclass(frozen=True)
class SpokenAudio:
    """Speech encoded as MP3."""

    mp3: bytes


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
class UnsupportedRecording(SajellyError):
    """The recording is not decodable WebM or Matroska audio, or it is empty."""

    code: ClassVar[str] = "unsupported_recording"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
    }


def validate_recording(recording: bytes) -> AudioInput:
    """Check a recording against the size limit and decode it to WAV.

    The limit is inclusive: a recording of exactly MAX_RECORDING_BYTES passes.
    WebM and Matroska audio pass if FFmpeg decodes them; the format is FFmpeg's
    to read, not ours.

    Args:
        recording: The submitted bytes, expected to be WebM audio.

    Returns:
        The decoded audio.

    Raises:
        RecordingTooLarge: If it is larger than MAX_RECORDING_BYTES.
        UnsupportedRecording: If it is not decodable WebM or Matroska audio,
            or it is empty.
    """
    if len(recording) > MAX_RECORDING_BYTES:
        size_mb = math.ceil(len(recording) * 10 / BYTES_PER_MB) / 10
        raise RecordingTooLarge(size_mb=size_mb)
    try:
        return AudioInput(wav=_wav_for_the_model(recording))
    except FFmpegError as error:
        raise UnsupportedRecording() from error


def _wav_for_the_model(recording: bytes) -> bytes:
    """Decode a WebM or Matroska recording and re-encode its audio as WAV."""
    output = io.BytesIO()
    with av.open(io.BytesIO(recording), mode="r") as source:
        if source.format.name != WEBM_DEMUXER or not source.streams.audio:
            raise UnsupportedRecording()
        with av.open(output, mode="w", format="wav") as target:
            # The PCM codec makes this an audio stream; PyAV's stubs cannot tell.
            stream = cast(
                AudioStream, target.add_stream(MODEL_CODEC, rate=MODEL_SAMPLE_RATE)
            )
            stream.layout = MODEL_LAYOUT
            resampler = av.AudioResampler(
                format=stream.format.name, layout=MODEL_LAYOUT, rate=MODEL_SAMPLE_RATE
            )
            decoded = False
            for frame in source.decode(audio=0):
                decoded = True
                for resampled in resampler.resample(frame):
                    target.mux(stream.encode(resampled))
            if not decoded:  # An audio track alone carries no speech.
                raise UnsupportedRecording()
            for resampled in resampler.resample(None):
                target.mux(stream.encode(resampled))
            target.mux(stream.encode(None))
    return output.getvalue()
