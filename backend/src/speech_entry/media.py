"""Audio in and out: decoding a recording to the model's WAV, and spoken audio.

This module is infrastructure around PyAV and the FFmpeg it bundles. It says
whether a recording can be decoded and converts it; whether Sajelly accepts a
recording is the service's decision (see validate_recording in service.py).
"""

import io
from dataclasses import dataclass
from typing import cast

import av
from av.audio.stream import AudioStream
from av.error import FFmpegError

# The WAV the audio model takes: its PCM codec, channel layout and sample rate.
MODEL_CODEC = "pcm_s16le"
MODEL_LAYOUT = "mono"
MODEL_SAMPLE_RATE = 24_000


@dataclass(frozen=True)
class AudioInput:
    """WAV audio as the model takes it: MODEL_CODEC, MODEL_LAYOUT, MODEL_SAMPLE_RATE."""

    wav: bytes


@dataclass(frozen=True)
class SpokenAudio:
    """Speech encoded as MP3."""

    mp3: bytes


@dataclass(frozen=True)
class DecodedRecording:
    """A recording FFmpeg decoded.

    Attributes:
        container: The name of the FFmpeg demuxer that read it, such as
            "matroska,webm" for WebM and Matroska.
        audio: Its first audio stream, as the WAV the model takes.
    """

    container: str
    audio: AudioInput


class UndecodableRecording(Exception):
    """FFmpeg cannot decode audio from the recording.

    The recording is empty or corrupt, or it holds no audio stream.
    """


def decode_to_wav(recording: bytes) -> DecodedRecording:
    """Decode a recording's first audio stream to the WAV the model takes.

    Args:
        recording: The bytes of a recording in any container FFmpeg reads.

    Returns:
        The container FFmpeg read, and the audio as WAV.

    Raises:
        UndecodableRecording: If FFmpeg cannot decode audio from it.
    """
    try:
        return _decode_to_wav(recording)
    except FFmpegError as error:
        raise UndecodableRecording() from error


def _decode_to_wav(recording: bytes) -> DecodedRecording:
    output = io.BytesIO()
    with av.open(io.BytesIO(recording), mode="r") as source:
        if not source.streams.audio:
            raise UndecodableRecording()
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
            if not decoded:  # An audio track with no samples holds no speech.
                raise UndecodableRecording()
            for resampled in resampler.resample(None):
                target.mux(stream.encode(resampled))
            target.mux(stream.encode(None))
        container = source.format.name
    audio = AudioInput(wav=output.getvalue())
    return DecodedRecording(container=container, audio=audio)
