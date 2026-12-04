"""Recordings the speech-entry tests submit, generated so each test controls them.

Every recording is silence in LAYOUT, at SAMPLE_RATE, the rate Opus works at,
so lengths are exact to one sample.
"""

import io
import wave
from fractions import Fraction
from functools import cache

import av

SAMPLE_RATE = 48_000
FRAME_SECONDS = 0.020  # The Opus encoder's frame.
FRAME_SAMPLES = round(FRAME_SECONDS * SAMPLE_RATE)
LAYOUT = "mono"
CHANNELS = len(av.AudioLayout(LAYOUT).channels)
SAMPLE_FORMAT = "s16"  # Signed 16-bit samples.
SAMPLE_BYTES = av.AudioFormat(SAMPLE_FORMAT).bytes


@cache
def webm_recording(seconds: float) -> bytes:
    """A WebM recording whose decoded audio lasts exactly the given seconds."""
    return _opus_recording("webm", _samples(seconds))


@cache
def matroska_recording(seconds: float) -> bytes:
    """The same Opus audio as webm_recording, in a Matroska container instead."""
    return _opus_recording("matroska", _samples(seconds))


@cache
def matroska_recording_with_webm_in_void(seconds: float) -> bytes:
    """A Matroska recording whose header hides a WebM DocType inside a Void.

    FFmpeg still decodes it. Only a reader that walks the header's elements sees
    its real DocType, Matroska.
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
    return _opus_recording("ogg", _samples(seconds))


@cache
def wav_recording(seconds: float) -> bytes:
    """Uncompressed audio in a WAV container instead of WebM."""
    output = io.BytesIO()
    with wave.open(output, "wb") as recording:
        recording.setnchannels(CHANNELS)
        recording.setsampwidth(SAMPLE_BYTES)
        recording.setframerate(SAMPLE_RATE)
        recording.writeframes(_silence(_samples(seconds)))
    return output.getvalue()


@cache
def webm_recording_of_size(size_bytes: int) -> bytes:
    """A one-frame WebM recording, padded to exactly size_bytes.

    The padding is space the container reserves for its index, so the
    recording stays valid WebM. Reserving it moves the index into that space,
    so a first try falls short by the index's size; a second adds it.
    """
    reserved = size_bytes - len(_opus_recording("webm", FRAME_SAMPLES))
    first_try = _opus_recording("webm", FRAME_SAMPLES, reserved)
    reserved += size_bytes - len(first_try)
    return _opus_recording("webm", FRAME_SAMPLES, reserved)


def _samples(seconds: float) -> int:
    return round(seconds * SAMPLE_RATE)


def _silence(samples: int) -> bytes:
    return bytes(SAMPLE_BYTES * CHANNELS * samples)


def _opus_recording(container_format: str, samples: int, reserved: int = 0) -> bytes:
    output = io.BytesIO()
    options = {"reserve_index_space": str(reserved)} if reserved else {}
    with av.open(
        output, mode="w", format=container_format, container_options=options
    ) as container:
        stream = container.add_stream("libopus", rate=SAMPLE_RATE)
        stream.layout = LAYOUT
        written = 0
        while written < samples:
            count = min(FRAME_SAMPLES, samples - written)
            frame = av.AudioFrame(
                format=SAMPLE_FORMAT, layout=stream.layout.name, samples=count
            )
            frame.planes[0].update(_silence(count))
            frame.sample_rate = SAMPLE_RATE
            frame.pts = written
            frame.time_base = Fraction(1, SAMPLE_RATE)
            container.mux(stream.encode(frame))
            written += count
        container.mux(stream.encode(None))
    return output.getvalue()
