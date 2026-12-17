"""Exercise the disposable probe's conversation and recovery HTTP contracts."""

import base64
import json
from collections.abc import Iterator
from typing import Any

import httpx2 as httpx
import pytest
from fastapi.testclient import TestClient

from app import (
    OpenAIProvider,
    ProviderError,
    app,
    get_provider,
)

RECORDING = base64.b64encode(b"\x1a\x45\xdf\xa3controlled audio").decode("ascii")
INITIAL = {
    "customer_name": "طارق حسين",
    "products": ["عجانة حلة صغيرة"],
    "total": 15000,
    "paid": 3000,
    "remaining": 12000,
    "currency": "EGP",
}


class ControlledProvider(OpenAIProvider):
    """Replace only the remote boundary, keeping real response parsing."""

    def __init__(self) -> None:
        self.models = {
            "transcription": "test",
            "interpretation": "test",
            "speech": "test",
            "voice": "coral",
        }
        self.calls: list[tuple[str, dict[str, Any] | None]] = []
        self.failure: str | None = None
        self.transcript = "طارق حسين اشترى عجانة بخمستاشر ألف ودفع تلاتة آلاف"
        self.entry = dict(INITIAL)

    def request(
        self,
        path: str,
        *,
        body: dict[str, Any] | None = None,
        audio: bytes | None = None,
    ) -> httpx.Response:
        self.calls.append((path, body))
        if self.failure == path:
            raise ProviderError("Controlled provider outage")
        if path == "audio/transcriptions":
            assert audio is not None
            return httpx.Response(200, json={"text": self.transcript})
        if path == "chat/completions":
            return httpx.Response(
                200,
                json={
                    "choices": [
                        {
                            "finish_reason": "stop",
                            "message": {
                                "content": json.dumps(
                                    {
                                        "entry": self.entry,
                                        "reply": "دي البيانات الحالية",
                                    }
                                )
                            },
                        }
                    ]
                },
            )
        assert path == "audio/speech"
        return httpx.Response(
            200, content=b"speech", headers={"content-type": "audio/mpeg"}
        )


@pytest.fixture
def probe() -> Iterator[tuple[TestClient, ControlledProvider]]:
    provider = ControlledProvider()
    app.dependency_overrides[get_provider] = lambda: provider
    try:
        with TestClient(app) as client:
            yield client, provider
    finally:
        app.dependency_overrides.clear()


def test_second_recording_carries_the_same_conversation(
    probe: tuple[TestClient, ControlledProvider],
) -> None:
    client, provider = probe
    first = client.post("/turn", json={"audio_base64": RECORDING}).json()
    assert first["turn"]["entry"] == INITIAL
    assert base64.b64decode(first["audio_base64"]) == b"speech"

    provider.transcript = "هو دفع أربعة آلاف مش تلاتة"
    provider.entry = {**INITIAL, "paid": 4000, "remaining": 11000}
    second = client.post(
        "/turn", json={"audio_base64": RECORDING, "history": [first["turn"]]}
    )

    assert second.status_code == 200
    assert second.json()["turn"]["entry"] == provider.entry
    interpretation_calls = [
        body for path, body in provider.calls if path == "chat/completions"
    ]
    latest = interpretation_calls[-1]
    assert latest is not None
    messages = latest["messages"]
    assert messages[1]["content"] == first["turn"]["transcript"]
    assert json.loads(messages[2]["content"])["entry"] == INITIAL
    assert messages[3]["content"] == provider.transcript
    assert latest["store"] is False


def test_speech_retry_does_not_reinterpret_the_correction(
    probe: tuple[TestClient, ControlledProvider],
) -> None:
    client, provider = probe
    provider.failure = "audio/speech"
    response = client.post("/turn", json={"audio_base64": RECORDING})
    result = response.json()
    assert response.status_code == 200
    assert result["turn"]["entry"] == INITIAL
    assert result["audio_base64"] is None
    assert result["audio_error"] == "Controlled provider outage"

    provider.failure = None
    previous_calls = len(provider.calls)
    retry = client.post("/speak", json={"text": result["turn"]["reply"]})
    assert retry.status_code == 200
    assert provider.calls[previous_calls:] == [
        (
            "audio/speech",
            {
                "model": "test",
                "voice": "coral",
                "input": result["turn"]["reply"],
                "instructions": "Speak clearly and naturally in Egyptian Arabic.",
                "response_format": "mp3",
            },
        )
    ]


@pytest.mark.parametrize("stage", ["audio/transcriptions", "chat/completions"])
def test_processing_failure_returns_no_successful_turn(
    probe: tuple[TestClient, ControlledProvider], stage: str
) -> None:
    client, provider = probe
    provider.failure = stage
    response = client.post("/turn", json={"audio_base64": RECORDING})
    assert response.status_code == 502
    assert "turn" not in response.json()
    provider.failure = None
    assert client.post("/turn", json={"audio_base64": RECORDING}).status_code == 200


@pytest.mark.parametrize(
    ("audio", "status"), [("!!!", 422), (base64.b64encode(b"not webm").decode(), 415)]
)
def test_invalid_audio_is_rejected_before_provider_invocation(
    probe: tuple[TestClient, ControlledProvider], audio: str, status: int
) -> None:
    client, provider = probe
    assert client.post("/turn", json={"audio_base64": audio}).status_code == status
    assert provider.calls == []


def test_probe_and_configuration_do_not_expose_credentials(
    probe: tuple[TestClient, ControlledProvider],
) -> None:
    client, _ = probe
    response = client.get("/")
    assert response.status_code == 200
    assert "getUserMedia" in response.text
    assert "localStorage" not in response.text
    assert "OPENAI_API_KEY" not in response.text
    assert client.get("/config").json()["interpretation"] == "test"
