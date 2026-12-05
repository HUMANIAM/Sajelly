"""Recordings the speech-entry tests submit, generated so each test controls them.

FFmpeg makes them, through PyAV: its aevalsrc source generates the sound, its
color source the picture, and its encoders and muxers write the container. A test chooses only the sound,
its length and the container. Lengths are whole Opus frames at SAMPLE_RATE,
the rate Opus works at, so they are exact to one sample.
"""

import io
from collections.abc import Iterator
from functools import cache
from typing import cast

import av
from av.audio.frame import AudioFrame
from av.audio.stream import AudioStream
from av.filter import Graph
from av.video.frame import VideoFrame
from av.video.stream import VideoStream

SAMPLE_RATE = 48_000
LAYOUT = "mono"
FRAME_SAMPLES = 960  # 20 ms: one Opus frame, and the frame aevalsrc makes.
FRAME_SECONDS = FRAME_SAMPLES / SAMPLE_RATE

# The sounds, as aevalsrc expressions of the time t in seconds.
SILENCE = "0"
TONE_HZ = 440
TONE_AMPLITUDE = 0.5  # Of full scale.

# The picture of a video-only recording: small, black, VP8 at 25 frames a second.
VIDEO_CODEC = "libvpx"
VIDEO_WIDTH = 16
VIDEO_HEIGHT = 16
VIDEO_RATE = 25


@cache
def webm_recording(seconds: float) -> bytes:
    """A WebM recording of silence whose decoded audio lasts exactly `seconds`."""
    return _recording("webm", "libopus", SILENCE, seconds)


@cache
def webm_tone_with_a_gap(tone_seconds: float, gap_seconds: float) -> bytes:
    """A WebM recording of a tone, a silent gap, then the tone again.

    The tone, TONE_HZ at TONE_AMPLITUDE, lasts tone_seconds each time; the gap
    between lasts gap_seconds.
    """
    gap_ends = tone_seconds + gap_seconds
    tone = f"{TONE_AMPLITUDE}*sin(2*PI*{TONE_HZ}*t)"
    sound = f"if(between(t,{tone_seconds},{gap_ends}),0,{tone})"
    return _recording("webm", "libopus", sound, gap_ends + tone_seconds)


@cache
def webm_video_only(seconds: float) -> bytes:
    """A WebM recording that holds a black video track and no audio track."""
    output = io.BytesIO()
    with av.open(output, mode="w", format="webm") as container:
        # A video codec makes this a video stream; PyAV's stubs cannot tell.
        stream = cast(VideoStream, container.add_stream(VIDEO_CODEC, rate=VIDEO_RATE))
        stream.width = VIDEO_WIDTH
        stream.height = VIDEO_HEIGHT
        picture = _frames(
            "color",
            "buffersink",
            color="black",
            size=f"{VIDEO_WIDTH}x{VIDEO_HEIGHT}",
            rate=str(VIDEO_RATE),
            duration=str(seconds),
        )
        for frame in picture:
            container.mux(stream.encode(cast(VideoFrame, frame)))
        container.mux(stream.encode(None))
    return output.getvalue()


@cache
def matroska_recording(seconds: float) -> bytes:
    """The same Opus audio as webm_recording, in a Matroska container instead."""
    return _recording("matroska", "libopus", SILENCE, seconds)


@cache
def matroska_recording_with_webm_in_void(seconds: float) -> bytes:
    """A Matroska recording whose header holds a Void with a WebM DocType in it.

    A Void is padding a reader skips. FFmpeg decodes the recording all the same.
    """
    recording = matroska_recording(seconds)
    header_size = recording[4]  # After the 4-byte EBML header ID.
    assert header_size & 0x80, "the EBML header's size is expected in one byte"
    webm_doc_type = b"\x42\x82\x84webm"  # DocType ID, a 4-byte size, "webm".
    void = b"\xec" + bytes([0x80 | len(webm_doc_type)]) + webm_doc_type
    resized = bytes([0x80 | ((header_size & 0x7F) + len(void))])
    return recording[:4] + resized + void + recording[5:]


@cache
def ogg_recording(seconds: float) -> bytes:
    """The same Opus audio as webm_recording, in an Ogg container instead."""
    return _recording("ogg", "libopus", SILENCE, seconds)


@cache
def wav_recording(seconds: float) -> bytes:
    """Uncompressed 16-bit silence in a WAV container instead of WebM."""
    return _recording("wav", "pcm_s16le", SILENCE, seconds)


@cache
def webm_recording_of_size(size_bytes: int) -> bytes:
    """A one-frame WebM recording, padded to exactly size_bytes.

    The padding is space the container reserves for its index, so the
    recording stays valid WebM. Reserving it moves the index into that space,
    so a first try falls short by the index's size; a second adds it.
    """
    reserved = size_bytes - len(_one_frame_webm())
    first_try = _one_frame_webm(reserved)
    reserved += size_bytes - len(first_try)
    return _one_frame_webm(reserved)


def _one_frame_webm(reserved: int = 0) -> bytes:
    return _recording("webm", "libopus", SILENCE, FRAME_SECONDS, reserved)


def _recording(
    container_format: str, codec: str, sound: str, seconds: float, reserved: int = 0
) -> bytes:
    """Encode the sound with the codec, and write it in the container format."""
    output = io.BytesIO()
    options = {"reserve_index_space": str(reserved)} if reserved else {}
    with av.open(
        output, mode="w", format=container_format, container_options=options
    ) as container:
        # An audio codec makes this an audio stream; PyAV's stubs cannot tell.
        stream = cast(AudioStream, container.add_stream(codec, rate=SAMPLE_RATE))
        stream.layout = LAYOUT
        for frame in _sound(sound, seconds):
            container.mux(stream.encode(frame))
        container.mux(stream.encode(None))
    return output.getvalue()


def _sound(sound: str, seconds: float) -> Iterator[AudioFrame]:
    """The frames FFmpeg's aevalsrc generates from an expression of the time t."""
    frames = _frames(
        "aevalsrc",
        "abuffersink",
        exprs=sound,
        channel_layout=LAYOUT,
        sample_rate=str(SAMPLE_RATE),
        nb_samples=str(FRAME_SAMPLES),
        duration=str(seconds),
    )
    return (cast(AudioFrame, frame) for frame in frames)


def _frames(
    source: str, sink: str, **options: str
) -> Iterator[AudioFrame | VideoFrame]:
    """The frames an FFmpeg source filter generates, until it ends."""
    graph = Graph()
    graph.add(source, **options).link_to(graph.add(sink))
    graph.configure()
    while True:
        try:
            frame = graph.pull()
        except EOFError:  # PyAV's end of a source is an EOFError.
            return
        yield frame
