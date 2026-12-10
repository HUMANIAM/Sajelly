"""Generate and inspect synthetic media recordings for testing."""

from __future__ import annotations

import io
from collections.abc import Callable, Iterator
from functools import cache
from typing import Literal, TypeVar

import av
from av.audio.frame import AudioFrame
from av.audio.stream import AudioStream
from av.container import OutputContainer
from av.filter import Graph
from av.packet import Packet
from av.stream import Stream
from av.video.frame import VideoFrame
from av.video.stream import VideoStream

Format = Literal["WebM", "Matroska", "Ogg", "WAV"]
CONTAINERS = {"WebM": "webm", "Matroska": "matroska", "Ogg": "ogg", "WAV": "wav"}

DEFAULT_DURATION = 0.1
SAMPLE_RATE = 48_000
OPUS_BIT_RATE = 32_000
VIDEO_RATE = 10
VIDEO_SIZE = 16
SOUND_EXPRESSION = "0.5*sin(2*PI*440*t)"

Frame = TypeVar("Frame", AudioFrame, VideoFrame)


@cache
def an_audio_record(
    format: Format = "WebM",
    duration: float = DEFAULT_DURATION,
    expression: str = SOUND_EXPRESSION,
) -> bytes:
    """Generate an audio recording of the supplied duration for testing.

    Args:
        format: Recording container. See Format.
        duration: Captured audio duration in seconds.
        expression: FFmpeg audio sample expression.

    Returns:
        Encoded audio recording.
    """
    output = io.BytesIO()
    with _open_container(output, format) as container:
        audio = _add_audio_track(container, format)
        container.start_encoding()
        _write_audio(container, audio, duration, expression)
    return output.getvalue()


@cache
def a_video_record(
    duration: float = DEFAULT_DURATION,
    with_audio: bool = False,
) -> bytes:
    """Generate a WebM video recording for testing.

    Args:
        duration: Duration in seconds, at video frame resolution.
        with_audio: Whether to include an audio track.

    Returns:
        Encoded video recording.
    """
    output = io.BytesIO()
    with _open_container(output, "WebM") as container:
        video = _add_video_track(container)
        audio = _add_audio_track(container, "WebM") if with_audio else None
        container.start_encoding()
        _write_video(container, video, duration)
        if audio is not None:
            _write_audio(container, audio, duration, SOUND_EXPRESSION)
    return output.getvalue()


def captured_duration(recording: bytes) -> float:
    """Measure audio duration independently from decoded source samples.

    Args:
        recording: Encoded recording with audio.

    Returns:
        Captured audio duration in seconds.
    """
    with av.open(io.BytesIO(recording), mode="r") as source:
        samples = 0
        for frame in source.decode(audio=0):
            assert frame.sample_rate == SAMPLE_RATE
            samples += frame.samples
    return samples / SAMPLE_RATE


def _open_container(output: io.BytesIO, format: Format) -> OutputContainer:
    return av.open(output, mode="w", format=CONTAINERS[format])


def _add_audio_track(container: OutputContainer, format: Format) -> AudioStream:
    codec: Literal["pcm_s16le", "libopus"] = (
        "pcm_s16le" if format == "WAV" else "libopus"
    )
    stream = container.add_stream(codec, rate=SAMPLE_RATE)
    stream.layout = "mono"
    if codec == "libopus":
        stream.codec_context.bit_rate = OPUS_BIT_RATE
    return stream


def _add_video_track(container: OutputContainer) -> VideoStream:
    stream = container.add_stream("libvpx", rate=VIDEO_RATE)
    stream.width = stream.height = VIDEO_SIZE
    return stream


def _write_audio(
    container: OutputContainer,
    stream: AudioStream,
    duration: float,
    expression: str,
) -> None:
    frames = (
        _frames(
            AudioFrame,
            "aevalsrc",
            "abuffersink",
            exprs=expression,
            channel_layout=stream.layout.name,
            sample_rate=str(stream.sample_rate),
            nb_samples="960",
            duration=str(duration),
        )
        if duration > 0
        else iter(())
    )
    _write_frames(container, stream.encode, frames)


def _write_video(
    container: OutputContainer,
    stream: VideoStream,
    duration: float,
) -> None:
    frames = _frames(
        VideoFrame,
        "color",
        "buffersink",
        color="black",
        size=f"{stream.width}x{stream.height}",
        rate=str(VIDEO_RATE),
        duration=str(duration),
    )
    _write_frames(container, stream.encode, frames)


def _write_frames(
    container: OutputContainer,
    encode: Callable[[Frame | None], list[Packet[Stream]]],
    frames: Iterator[Frame],
) -> None:
    """Encode frames and mux their packets into the container.

    Args:
        container: Destination media container.
        encode: Frame encoding callback.
        frames: Raw media frames.

    Flushes the encoder before returning.
    """
    for frame in frames:
        container.mux(encode(frame))
    container.mux(encode(None))


def _frames(
    frame_type: type[Frame],
    source: str,
    sink: str,
    **options: str,
) -> Iterator[Frame]:
    """Generate synthetic media frames incrementally.

    Args:
        frame_type: Expected frame type.
        source: Source filter name.
        sink: Sink filter name.
        **options: Source filter configuration.

    Returns:
        Iterator of generated frames.

    Raises:
        TypeError: If the graph produces an unexpected frame type.
    """
    graph = Graph()
    graph.add(source, **options).link_to(graph.add(sink))
    graph.configure()
    while True:
        try:
            frame = graph.pull()
        except EOFError:
            return
        if not isinstance(frame, frame_type):
            raise TypeError("Unexpected frame type.")
        yield frame
