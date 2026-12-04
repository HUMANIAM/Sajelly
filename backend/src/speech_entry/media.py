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

# WebM is the EBML file whose header declares the DocType "webm". FFmpeg reads
# WebM and Matroska with one demuxer, so only the DocType tells them apart.
EBML_HEADER_ID = 0x1A45DFA3
EBML_DOC_TYPE_ID = 0x4282
WEBM_DOC_TYPE = b"webm"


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
    """The recording is not decodable WebM audio, or it is empty."""

    code: ClassVar[str] = "unsupported_recording"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": "مقدرناش نسمع التسجيل ده. سجّل تاني من التطبيق.",
    }


def validate_recording(recording: bytes) -> AudioInput:
    """Check a recording against the size limit and decode it to WAV.

    Args:
        recording: The submitted bytes, expected to be WebM audio.

    Returns:
        The decoded audio.

    Raises:
        RecordingTooLarge: If it is larger than MAX_RECORDING_BYTES.
        UnsupportedRecording: If it is not decodable WebM audio, or it is empty.
    """
    if len(recording) > MAX_RECORDING_BYTES:
        size_mb = math.ceil(len(recording) * 10 / BYTES_PER_MB) / 10
        raise RecordingTooLarge(size_mb=size_mb)
    if _doc_type(recording) != WEBM_DOC_TYPE:
        raise UnsupportedRecording()
    try:
        return AudioInput(wav=_wav_for_the_model(recording))
    except FFmpegError as error:
        raise UnsupportedRecording() from error


def _doc_type(recording: bytes) -> bytes | None:
    """The DocType an EBML file's header declares, or None for any other file.

    The header's elements are read one by one, by their sizes, so an element
    that holds other bytes, such as a Void, is skipped rather than searched.
    """
    header = _ebml_element(recording, 0)
    if header is None or header[0] != EBML_HEADER_ID:
        return None
    _, at, end = header
    while at < end:
        element = _ebml_element(recording, at)
        if element is None:
            return None
        element_id, data_start, data_end = element
        if element_id == EBML_DOC_TYPE_ID:
            return recording[data_start:data_end]
        at = data_end
    return None


def _ebml_element(data: bytes, at: int) -> tuple[int, int, int] | None:
    """The EBML element at `at`: its ID, and where its data starts and ends."""
    element_id = _ebml_vint(data, at, keep_marker=True)
    if element_id is None:
        return None
    size = _ebml_vint(data, at + element_id[1], keep_marker=False)
    if size is None:
        return None
    start = at + element_id[1] + size[1]
    return element_id[0], start, start + size[0]


def _ebml_vint(data: bytes, at: int, keep_marker: bool) -> tuple[int, int] | None:
    """The EBML variable-size integer at `at`: its value and its length.

    Its first byte's leading zeros give its length. An ID keeps the marker bit
    that ends them; a size drops it.
    """
    if at >= len(data) or data[at] == 0:
        return None
    length = 9 - data[at].bit_length()
    if at + length > len(data):
        return None
    value = int.from_bytes(data[at : at + length], "big")
    if not keep_marker:
        value &= (1 << (7 * length)) - 1
    return value, length


def _wav_for_the_model(recording: bytes) -> bytes:
    """Decode a WebM recording and re-encode its audio as the model's WAV."""
    output = io.BytesIO()
    with av.open(io.BytesIO(recording), mode="r") as source:
        if not source.streams.audio:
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
            for frame in source.decode(audio=0):
                for resampled in resampler.resample(frame):
                    target.mux(stream.encode(resampled))
            for resampled in resampler.resample(None):
                target.mux(stream.encode(resampled))
            target.mux(stream.encode(None))
    return output.getvalue()
