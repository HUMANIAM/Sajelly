"""Recordings the tests submit, described the way the requirements describe them.

a_recording(format, size, audio, duration) gives a recording by its format,
its exact size in bytes, its audio and its duration. Its defaults make a valid recording, WebM with sound at
its own size, so a test names only the property it varies. FFmpeg makes each
recording once per test run, through PyAV.
"""

import io
from collections.abc import Iterator
from functools import cache
from typing import Literal, cast

import av
from av.audio.frame import AudioFrame
from av.filter import Graph
from av.video.frame import VideoFrame

Format = Literal["WebM", "Matroska", "Ogg", "WAV"]
Audio = Literal["sound", "cut off", "no samples", "no audio track"]
CONTAINERS = {"WebM": "webm", "Matroska": "matroska", "Ogg": "ogg", "WAV": "wav"}

# The sound: a tone, a silent gap, then the tone again.
TONE_SECONDS = 0.5
GAP_SECONDS = 0.5
SOUND_SECONDS = 2 * TONE_SECONDS + GAP_SECONDS
TONE_AMPLITUDE = 0.5  # Of full scale.
SOUND = (
    f"if(between(t,{TONE_SECONDS},{TONE_SECONDS + GAP_SECONDS}),0,"
    f"{TONE_AMPLITUDE}*sin(2*PI*440*t))"
)
SAMPLE_RATE = 48_000  # The rate Opus works at.
CUT_OFF_BYTES = 64  # Within the header, before any audio.


@cache
def a_recording(
    format: Format = "WebM",
    size: int | None = None,
    audio: Audio = "sound",
    duration: float = SOUND_SECONDS,
) -> bytes:
    """A recording of a format, an exact size in bytes and its audio.

    Args:
        format: The container. WebM, Matroska and Ogg carry Opus, as browsers
            record it; WAV carries uncompressed 16-bit audio.
        size: The exact size in bytes, or None for the recording's own size.
            0 is an empty recording; other sizes pad WebM or Matroska with
            space they reserve for their index.
        audio: "sound", a tone, a silent gap, then the tone again (SOUND);
            "cut off", the recording cut off within its header, before any
            audio; "no samples", an audio track that holds none; "no audio
            track", a video track only.
        duration: Captured audio duration in seconds for a sound recording.
    """
    if size == 0:
        return b""
    if audio == "no audio track":
        return _video_only(CONTAINERS[format])
    seconds = 0.0 if audio == "no samples" else duration
    recording = _encoded(format, seconds)
    if audio == "cut off":
        return recording[:CUT_OFF_BYTES]
    if size is None:
        return recording
    # Reserving space moves the index into it, so a first try falls short by
    # the index's size; a second adds it.
    reserved = size - len(recording)
    reserved += size - len(_encoded(format, seconds, reserved))
    recording = _encoded(format, seconds, reserved)
    assert len(recording) == size, f"{len(recording)} bytes, not {size}"
    return recording


def captured_duration(recording: bytes) -> float:
    """Measure the captured seconds of a sound fixture independently of Sajelly.

    Count its decoded source samples, not container timestamps or the
    application's normalized output. These fixtures use 48 kHz mono audio.
    """
    with av.open(io.BytesIO(recording), mode="r") as source:
        samples = 0
        for frame in source.decode(audio=0):
            assert frame.sample_rate == SAMPLE_RATE
            samples += frame.samples
    return samples / SAMPLE_RATE


def _encoded(format: Format, seconds: float, reserved: int = 0) -> bytes:
    """The sound, encoded and written in the format's container."""
    codec: Literal["pcm_s16le", "libopus"] = (
        "pcm_s16le" if format == "WAV" else "libopus"
    )
    options = {"reserve_index_space": str(reserved)} if reserved else {}
    output = io.BytesIO()
    with av.open(
        output, mode="w", format=CONTAINERS[format], container_options=options
    ) as container:
        stream = container.add_stream(codec, rate=SAMPLE_RATE)
        stream.layout = "mono"
        if format != "WAV" and seconds > SOUND_SECONDS:
            # Keep long duration fixtures independent of the encoded size limit.
            stream.codec_context.bit_rate = 32_000
        container.start_encoding()  # Writes the header, even with no samples.
        sound = _frames(
            "aevalsrc",
            "abuffersink",
            exprs=SOUND,
            channel_layout="mono",
            sample_rate=str(SAMPLE_RATE),
            nb_samples="960",  # 20 ms, one Opus frame.
            duration=str(seconds),
        )
        for frame in sound:
            container.mux(stream.encode(cast(AudioFrame, frame)))
        container.mux(stream.encode(None))
    return output.getvalue()


def _video_only(container_format: str) -> bytes:
    """One second of a small black VP8 picture, with no audio track."""
    output = io.BytesIO()
    with av.open(output, mode="w", format=container_format) as container:
        stream = container.add_stream("libvpx", rate=25)
        stream.width = stream.height = 16
        picture = _frames(
            "color", "buffersink", color="black", size="16x16", rate="25", duration="1"
        )
        for frame in picture:
            container.mux(stream.encode(cast(VideoFrame, frame)))
        container.mux(stream.encode(None))
    return output.getvalue()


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
