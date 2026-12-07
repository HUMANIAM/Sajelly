"""Audio decoding: a recording, as 16-bit PCM WAV in a requested format.

Its callers say which WAV they need; it knows nothing of who they are or what
they accept. It is built on PyAV and the FFmpeg it bundles, and its contract
names neither: replacing them changes this module alone.
"""

import io
from dataclasses import dataclass
from enum import Enum
from typing import cast

import av
from av.audio.stream import AudioStream
from av.error import FFmpegError


class Container(Enum):
    """The container a recording came in. WebM, a subset of Matroska, is MATROSKA."""

    MATROSKA = "matroska"
    OGG = "ogg"
    WAV = "wav"
    OTHER = "other"


@dataclass(frozen=True)
class WavFormat:
    """The format of a 16-bit PCM WAV.

    Attributes:
        channels: 1 for mono, or 2 for stereo.
        sample_rate: Samples per second.
    """

    channels: int
    sample_rate: int


@dataclass(frozen=True)
class DecodedRecording:
    """A decoded recording.

    Attributes:
        container: The container it came in.
        wav: Its first audio stream, as WAV in the requested format.
    """

    container: Container
    wav: bytes


class UndecodableRecording(Exception):
    """A recording's audio cannot be decoded.

    The recording is empty or corrupt, or it holds no audio stream.
    """


def decode_to_wav(recording: bytes, wav_format: WavFormat) -> DecodedRecording:
    """Decode a recording's first audio stream to WAV in the requested format.

    Args:
        recording: The bytes of a recording.
        wav_format: The format of the WAV to decode it to.

    Returns:
        The container the recording came in, and its audio as WAV.

    Raises:
        UndecodableRecording: If its audio cannot be decoded.
    """
    try:
        return _decode_to_wav(recording, wav_format)
    except FFmpegError as error:
        raise UndecodableRecording() from error


# FFmpeg's names, which stay inside this module: the containers it reads (it
# reads WebM and Matroska as one), the channel layouts, and 16-bit PCM.
_CONTAINERS = {
    "matroska,webm": Container.MATROSKA,
    "ogg": Container.OGG,
    "wav": Container.WAV,
}
_LAYOUTS = {1: "mono", 2: "stereo"}
_PCM_16_BIT = "pcm_s16le"


def _decode_to_wav(recording: bytes, wav_format: WavFormat) -> DecodedRecording:
    layout = _LAYOUTS[wav_format.channels]
    output = io.BytesIO()
    with av.open(io.BytesIO(recording), mode="r") as source:
        if not source.streams.audio:
            raise UndecodableRecording()
        with av.open(output, mode="w", format="wav") as target:
            # A PCM codec makes this an audio stream; PyAV's stubs cannot tell.
            stream = cast(
                AudioStream,
                target.add_stream(_PCM_16_BIT, rate=wav_format.sample_rate),
            )
            stream.layout = layout
            resampler = av.AudioResampler(
                format=stream.format.name, layout=layout, rate=wav_format.sample_rate
            )
            for frame in source.decode(audio=0):
                for resampled in resampler.resample(frame):
                    target.mux(stream.encode(resampled))
            for resampled in resampler.resample(None):
                target.mux(stream.encode(resampled))
            target.mux(stream.encode(None))
        container = _CONTAINERS.get(source.format.name, Container.OTHER)
    return DecodedRecording(container=container, wav=output.getvalue())
