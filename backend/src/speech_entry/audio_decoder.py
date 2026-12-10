"""Audio decoding: a recording, as 16-bit PCM WAV in a requested format.

Its callers say which WAV they need; it knows nothing of who they are or what
they accept. It is built on PyAV and the FFmpeg it bundles, and its contract
names neither: replacing them changes this module alone.
"""

import io
from collections.abc import Iterator
from dataclasses import dataclass
from enum import Enum
from typing import Final

import av
from av.audio.frame import AudioFrame
from av.container import InputContainer
from av.error import FFmpegError


class Container(Enum):
    """The container a recording came in. WebM, a subset of Matroska, is MATROSKA."""

    MATROSKA = "matroska"
    OGG = "ogg"
    WAV = "wav"
    OTHER = "other"


class DecodeFormat(Enum):
    """The supported decoded audio formats."""

    WAV_PCM16 = "wav_pcm16"


@dataclass(frozen=True)
class DecodeTarget:
    """The requested decoded audio format.

    Attributes:
        format: The requested encoding and container.
        channels: 1 for mono, or 2 for stereo.
        sample_rate: Samples per second.
    """

    format: DecodeFormat
    channels: int
    sample_rate: int


@dataclass(frozen=True)
class DecodedRecording:
    """A decoded recording.

    Attributes:
        container: The container it came in.
        audio: Its first audio stream in the requested target.
    """

    container: Container
    audio: bytes


class UndecodableRecording(Exception):
    """A recording's audio cannot be decoded.

    The recording is empty or corrupt, or it holds no audio stream.
    """


class DecodedDurationExceeded(Exception):
    """Normalized audio exceeds the caller's supplied duration limit."""


def decode_to(
    recording: bytes, target: DecodeTarget, max_seconds: float
) -> DecodedRecording:
    """Decode a recording's first audio stream in the requested target.

    Args:
        recording: The bytes of a recording.
        target: The requested output format, channels and sample rate.
        max_seconds: Finite, nonnegative maximum normalized audio duration.
            Complete normalized sample frames within the limit are permitted.

    Returns:
        The source container and audio in the requested target.

    Raises:
        UndecodableRecording: If its audio cannot be decoded.
        DecodedDurationExceeded: If the next output chunk would exceed the
            duration limit, including output from flushing. No partial audio
            is returned.
    """
    try:
        return _decode_to_wav(recording, target)
    except FFmpegError as error:
        raise UndecodableRecording() from error


def decode_frames(
    source: InputContainer, target: DecodeTarget
) -> Iterator[AudioFrame]:
    """Decode and normalize the first audio stream incrementally.

    Args:
        source: An open input container, owned and closed by the caller.
        target: The requested output format, channels and sample rate.

    Returns:
        An iterator of normalized audio frames, including resampler flush
        output. Each frame's samples are counted per channel.

    Raises:
        UndecodableRecording: If the source audio cannot be decoded.
    """
    raise NotImplementedError


# FFmpeg's names, which stay inside this module: the containers it reads (it
# reads WebM and Matroska as one), the channel layouts, and 16-bit PCM.
_CONTAINERS = {
    "matroska,webm": Container.MATROSKA,
    "ogg": Container.OGG,
    "wav": Container.WAV,
}
_LAYOUTS = {1: "mono", 2: "stereo"}
# Final keeps the exact codec name as its type, so the type checker knows
# add_stream returns an audio stream.
_PCM_16_BIT: Final = "pcm_s16le"


def _decode_to_wav(recording: bytes, wav_format: DecodeTarget) -> DecodedRecording:
    with av.open(io.BytesIO(recording), mode="r") as source:
        if not source.streams.audio:
            raise UndecodableRecording()
        output = io.BytesIO()
        with av.open(output, mode="w", format="wav") as target:
            # The encoder resamples each frame to the stream's format, layout and
            # rate, and encoding None flushes it.
            stream = target.add_stream(
                _PCM_16_BIT,
                rate=wav_format.sample_rate,
                layout=_LAYOUTS[wav_format.channels],
            )
            for frame in source.decode(audio=0):
                target.mux(stream.encode(frame))
            target.mux(stream.encode(None))
        return DecodedRecording(
            container=_CONTAINERS.get(source.format.name, Container.OTHER),
            audio=output.getvalue(),
        )
