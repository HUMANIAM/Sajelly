"""Verify the audio decoder's contract: extract audio in the requested format."""

import io
import math
import wave
from array import array
from unittest.mock import Mock

import pytest
from av.audio.frame import AudioFrame
from src.speech_entry import audio_decoder
from src.speech_entry.audio_decoder import (
    Container,
    DecodedDurationExceeded,
    DecodeFormat,
    DecodeTarget,
    UndecodableRecording,
    decode_to,
)

from sajelly_testing_helpers.recordings import Format, a_video_record, an_audio_record

# WAV formats a caller may request: mono at 24 kHz, and stereo at 16 kHz.
MONO_24K = DecodeTarget(DecodeFormat.WAV_PCM16, channels=1, sample_rate=24_000)
STEREO_16K = DecodeTarget(DecodeFormat.WAV_PCM16, channels=2, sample_rate=16_000)

TEST_DURATION_LIMIT = 10.0  # Generous duration limit for short fixtures.

FULL_SCALE = 32_768  # The largest magnitude of a 16-bit sample.
TONE_LEVEL = 0.5 / math.sqrt(2)  # A sine's RMS level.
TONE_LEVEL_TOLERANCE = 0.001
SILENCE_LEVEL = 0.01  # -40 dBFS: quiet enough to be the gap.


def _level(wav: bytes, start: float, end: float) -> float:
    """The RMS level of a mono 16-bit WAV between two times, of full scale."""
    with wave.open(io.BytesIO(wav), "rb") as audio:
        rate = audio.getframerate()
        audio.setpos(round(start * rate))
        samples = array("h", audio.readframes(round((end - start) * rate)))
    mean_square = sum(sample * sample for sample in samples) / len(samples)
    return math.sqrt(mean_square) / FULL_SCALE


def _wav_shape(wav: bytes) -> tuple[int, int, int, float]:
    """A WAV's channels, sample width in bytes, sample rate and seconds."""
    with wave.open(io.BytesIO(wav), "rb") as audio:
        seconds = audio.getnframes() / audio.getframerate()
        return (
            audio.getnchannels(),
            audio.getsampwidth(),
            audio.getframerate(),
            seconds,
        )


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-001")
def test_preserves_sound_and_silence_levels() -> None:
    # Given a WebM recording: a tone for 0.5 s, a 0.5 s silent gap, the tone again
    recording = an_audio_record(
        duration=1.5, expression="if(between(t,0.5,1.0),0,0.5*sin(2*PI*440*t))"
    )

    # When it is decoded to mono WAV
    decoded_recording = decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)

    # Then the sound levels are preserved within tolerance
    # and the silent interval remains quiet.
    # Measure within each interval, away from its edges.
    assert _level(decoded_recording.audio, 0.1, 0.4) == pytest.approx(
        TONE_LEVEL, abs=TONE_LEVEL_TOLERANCE
    )
    assert _level(decoded_recording.audio, 0.6, 0.9) < SILENCE_LEVEL
    assert _level(decoded_recording.audio, 1.1, 1.4) == pytest.approx(
        TONE_LEVEL, abs=TONE_LEVEL_TOLERANCE
    )


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.parametrize(
    "target",
    [
        pytest.param(
            MONO_24K,  # Mono at 24 kHz
            marks=pytest.mark.id("TC-AUDIO-001-002"),
            id="TC-AUDIO-001-002",
        ),
        pytest.param(
            STEREO_16K,  # Stereo at 16 kHz
            marks=pytest.mark.id("TC-AUDIO-001-003"),
            id="TC-AUDIO-001-003",
        ),
    ],
)
def test_decodes_to_the_requested_format(target: DecodeTarget) -> None:
    # Given a short audio recording and a requested output format
    recording_duration = 0.1
    recording = an_audio_record(duration=recording_duration)

    # When the recording is decoded to the requested format
    decoded_recording = decode_to(recording, target, TEST_DURATION_LIMIT)

    # Then the decoded recording has the requested format
    # and preserves the original duration
    channels, sample_width, sample_rate, duration = _wav_shape(decoded_recording.audio)
    assert channels == target.channels
    assert sample_rate == target.sample_rate
    assert sample_width == 2  # 16-bit PCM uses two bytes per sample.
    assert duration == recording_duration


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.parametrize(
    ("format", "expected_container"),
    [
        pytest.param(
            "WebM",
            Container.MATROSKA,
            marks=pytest.mark.id("TC-AUDIO-001-004"),
            id="TC-AUDIO-001-004",
        ),
        pytest.param(
            "Ogg",
            Container.OGG,
            marks=pytest.mark.id("TC-AUDIO-001-005"),
            id="TC-AUDIO-001-005",
        ),
        pytest.param(
            "WAV",
            Container.WAV,
            marks=pytest.mark.id("TC-AUDIO-001-006"),
            id="TC-AUDIO-001-006",
        ),
    ],
)
def test_identifies_source_container(
    format: Format, expected_container: Container
) -> None:
    # Given audio in the selected source container
    recording = an_audio_record(format=format)

    # When decoded to mono WAV
    decoded_recording = decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)

    # Then the source container is identified
    assert decoded_recording.container == expected_container


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-007")
def test_rejects_empty_recording() -> None:
    # Given an empty recording
    recording = b""

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-008")
def test_rejects_corrupt_recording() -> None:
    # Given bytes that do not encode a recording
    recording = b"not a recording"

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-009")
def test_rejects_recording_without_audio_track() -> None:
    # Given a video recording with no audio track
    recording = a_video_record(with_audio=False)

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-010")
def test_rejects_recording_without_audio_samples() -> None:
    # Given an audio container with no captured samples
    recording = an_audio_record(duration=0)

    # When the recording is decoded
    # Then decoding raises UndecodableRecording
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-011")
def test_accepts_audio_below_maximum_decoded_duration() -> None:
    # Given audio one output sample shorter than the decoded duration limit
    recording_duration = 0.1
    recording = an_audio_record(format="WAV", duration=recording_duration)
    # Duration of one sample in seconds.
    one_sample_duration = 1 / MONO_24K.sample_rate
    maximum_decoded_duration = recording_duration + one_sample_duration

    # When decoded within the supplied limit
    decoded_recording = decode_to(recording, MONO_24K, maximum_decoded_duration)

    # Then decoding succeeds and preserves the captured duration
    assert _wav_shape(decoded_recording.audio)[3] == recording_duration


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-012")
def test_accepts_audio_at_maximum_decoded_duration() -> None:
    # Given audio exactly at the decoded duration limit
    maximum_decoded_duration = 0.1
    recording = an_audio_record(format="WAV", duration=maximum_decoded_duration)

    # When decoded within the supplied limit
    decoded_recording = decode_to(recording, MONO_24K, maximum_decoded_duration)

    # Then decoding succeeds and preserves the captured duration
    assert _wav_shape(decoded_recording.audio)[3] == maximum_decoded_duration


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-013")
def test_rejects_audio_one_sample_above_maximum_decoded_duration() -> None:
    # Given audio one output sample longer than the decoded duration limit
    recording_duration = 0.1
    recording = an_audio_record(format="WAV", duration=recording_duration)
    # Duration of one sample in seconds.
    one_sample_duration = 1 / MONO_24K.sample_rate
    maximum_decoded_duration = recording_duration - one_sample_duration

    # When the recording is decoded with the supplied limit
    # Then decoding raises DecodedDurationExceeded
    with pytest.raises(DecodedDurationExceeded):
        decode_to(recording, MONO_24K, maximum_decoded_duration)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-014")
def test_rejects_long_recording_with_short_duration_limit() -> None:
    # Given a recording much longer than the supplied decoding limit
    recording = an_audio_record(duration=30.0)
    maximum_decoded_duration = 1.0

    # When the recording is decoded with the supplied limit
    # Then decoding raises DecodedDurationExceeded
    with pytest.raises(DecodedDurationExceeded):
        decode_to(recording, MONO_24K, maximum_decoded_duration)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-015")
def test_stops_requesting_frames_when_duration_limit_is_exceeded(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given a one-second limit and a source producing half-second audio frames
    recording = an_audio_record(duration=2.0)
    target = MONO_24K
    maximum_decoded_duration = 1.0
    frame_duration = 0.5
    samples_per_frame = int(frame_duration * target.sample_rate)

    frames = []
    for _ in range(3):
        frame = AudioFrame(format="s16", layout="mono", samples=samples_per_frame)
        frame.sample_rate = target.sample_rate
        for plane in frame.planes:
            plane.update(bytes(plane.buffer_size))  # Silence.
        frames.append(frame)

    request_frame = Mock(
        side_effect=[*frames, AssertionError("Requested a frame after exceeding limit")]
    )
    frame_source = Mock(return_value=iter(request_frame, None))
    monkeypatch.setattr(audio_decoder, "_decode_frames", frame_source)

    # When the recording is decoded within the supplied limit
    # Then the third frame exceeds the limit and no further frame is requested
    with pytest.raises(DecodedDurationExceeded):
        decode_to(recording, target, maximum_decoded_duration)

    frame_source.assert_called_once()
    assert request_frame.call_count == 3


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-016")
def test_rejects_audio_stream_that_decodes_to_no_samples(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given a recording with an audio stream whose decoding yields no samples
    recording = an_audio_record()
    monkeypatch.setattr(audio_decoder, "_decode_frames", Mock(return_value=iter([])))

    # When the recording is decoded
    # Then decoding raises UndecodableRecording, not an empty WAV
    with pytest.raises(UndecodableRecording):
        decode_to(recording, MONO_24K, TEST_DURATION_LIMIT)


@pytest.mark.requirement("AUDIO-001")
@pytest.mark.id("TC-AUDIO-001-017")
def test_keeps_every_sample_at_a_limit_floating_point_cannot_represent(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    # Given 27 samples at 24 kHz, and a limit of exactly 27 samples in seconds,
    # which floating point holds as just under 27 samples
    recording = an_audio_record()
    samples = 27
    frame = AudioFrame(format="s16", layout="mono", samples=samples)
    frame.sample_rate = MONO_24K.sample_rate
    for plane in frame.planes:
        plane.update(bytes(plane.buffer_size))  # Silence.
    monkeypatch.setattr(
        audio_decoder, "_decode_frames", Mock(return_value=iter([frame]))
    )
    maximum_decoded_duration = samples / MONO_24K.sample_rate

    # When decoded within that limit
    decoded_recording = decode_to(recording, MONO_24K, maximum_decoded_duration)

    # Then every sample is kept
    with wave.open(io.BytesIO(decoded_recording.audio), "rb") as audio:
        assert audio.getnframes() == samples
