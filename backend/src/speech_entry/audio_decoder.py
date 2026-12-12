"""Audio decoding: a recording, as 16-bit PCM WAV in a requested format.

Its callers say which WAV they need; it knows nothing of who they are or what
they accept. It is built on PyAV and the FFmpeg it bundles, and its contract
names neither: replacing them changes this module alone.
"""

import io
import math
import wave
from collections.abc import Iterator
from dataclasses import dataclass
from enum import Enum

import av
from av.audio.frame import AudioFrame
from av.audio.resampler import AudioResampler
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

    The recording is empty or corrupt, it holds no audio stream, or its audio
    decodes to no samples.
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
    # The tolerance avoids a floating-point precision error. A limit of exactly
    # 27 samples at 24 kHz is 27 / 24000 seconds, but (27 / 24000) * 24000 gives
    # 26.999999999999996, which rounds down to 26 and drops the last sample.
    # A millionth of a sample is small enough never to let an extra one through.
    precision_tolerance = 1e-6
    max_samples = math.floor(max_seconds * target.sample_rate + precision_tolerance)

    try:
        with av.open(io.BytesIO(recording), mode="r") as audio_source:
            if not audio_source.streams.audio:
                raise UndecodableRecording()

            match target.format:
                case DecodeFormat.WAV_PCM16:
                    output = _decode_to_wav(audio_source, target, max_samples)

            container = _CONTAINERS.get(audio_source.format.name, Container.OTHER)
    except FFmpegError as error:
        raise UndecodableRecording() from error
    return DecodedRecording(container=container, audio=output.getvalue())


# FFmpeg's names, which stay inside this module: the containers it reads (it
# reads WebM and Matroska as one), the channel layouts, and 16-bit samples.
_CONTAINERS = {
    "matroska,webm": Container.MATROSKA,
    "ogg": Container.OGG,
    "wav": Container.WAV,
}
_LAYOUTS = {1: "mono", 2: "stereo"}
_PCM_16_BIT = "s16"
_BYTES_PER_SAMPLE = 2


def _decode_to_wav(
    audio_source: InputContainer, target: DecodeTarget, max_samples: int
) -> io.BytesIO:
    """Decode the first audio stream to WAV in the target format.

    Raises:
        DecodedDurationExceeded: If the audio holds more than max_samples.
        UndecodableRecording: If the audio holds no samples.
    """
    bytes_per_frame = target.channels * _BYTES_PER_SAMPLE
    output = io.BytesIO()

    with wave.open(output, "wb") as wav:
        wav.setnchannels(target.channels)
        wav.setsampwidth(_BYTES_PER_SAMPLE)
        wav.setframerate(target.sample_rate)

        samples = 0
        for frame in _decode_frames(audio_source, target):
            samples += frame.samples
            if samples > max_samples:
                raise DecodedDurationExceeded()

            # FFmpeg may pad a plane, the memory holding a frame's samples,
            # beyond those samples.
            padded_decoded_frame_bytes = bytes(frame.planes[0])
            decoded_frame_size = frame.samples * bytes_per_frame
            decoded_frame_bytes = padded_decoded_frame_bytes[:decoded_frame_size]
            wav.writeframesraw(decoded_frame_bytes)

        if samples == 0:
            raise UndecodableRecording()
    return output


def _decode_frames(
    audio_source: InputContainer, target: DecodeTarget
) -> Iterator[AudioFrame]:
    """Decode and normalize the first audio stream incrementally.

    Args:
        audio_source: An open input container, owned and closed by the caller.
        target: The requested output format, channels and sample rate.

    Returns:
        An iterator of normalized audio frames, including resampler flush
        output. Each frame's samples are counted per channel.

    Raises:
        UndecodableRecording: If the source audio cannot be decoded.
    """
    resampler = AudioResampler(
        format=_PCM_16_BIT,
        layout=_LAYOUTS[target.channels],
        rate=target.sample_rate,
    )
    for frame in audio_source.decode(audio=0):
        yield from resampler.resample(frame)
    yield from resampler.resample(None)  # Flushes the resampler.
