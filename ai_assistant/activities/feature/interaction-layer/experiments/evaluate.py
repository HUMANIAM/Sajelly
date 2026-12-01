"""Score real recordings and a synthetic voice correction via the probe API."""

import argparse
import base64
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import httpx2 as httpx

GROUND_TRUTH = (
    Path(__file__).resolve().parents[5]
    / "product-backlog/data/voice_entry/audio_transcript.json"
)
CORRECTED_PAID = 1225
CORRECTION = (
    "صحح العربون بس، هو دفع ألف ومتين وخمسة وعشرين جنيه. باقي البيانات زي ما هي."
)


def post(client: httpx.Client, path: str, body: dict[str, Any]) -> dict[str, Any]:
    response = client.post(path, json=body)
    if not response.is_success:
        raise RuntimeError(f"{path}: HTTP {response.status_code}: {response.text}")
    result: dict[str, Any] = response.json()
    return result


def convert_audio(audio: bytes, *, to_webm: bool) -> bytes:
    command = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", "pipe:0"]
    command += (
        ["-c:a", "libopus", "-f", "webm", "pipe:1"] if to_webm else ["-f", "null", "-"]
    )
    result = subprocess.run(
        command, input=audio, capture_output=True, timeout=30, check=True
    )
    return result.stdout


def playable(result: dict[str, Any]) -> bool:
    encoded = result.get("audio_base64")
    if not encoded or result.get("audio_error"):
        return False
    try:
        convert_audio(base64.b64decode(encoded, validate=True), to_webm=False)
        return True
    except (ValueError, subprocess.SubprocessError):
        return False


def evaluate_case(
    client: httpx.Client,
    case: dict[str, Any],
    correction_audio: bytes | None,
) -> dict[str, Any]:
    started = time.monotonic()
    report: dict[str, Any] = {"test_id": case["test_id"], "passed": False}
    try:
        original = (GROUND_TRUTH.parent / case["input"]["audio_file"]).read_bytes()
        first = post(
            client,
            "/turn",
            {"audio_base64": base64.b64encode(original).decode("ascii"), "history": []},
        )
        actual = first["turn"]["entry"]
        expected = case["expected_output"]
        mismatches = {
            field: {"expected": value, "actual": actual.get(field)}
            for field, value in expected.items()
            if actual.get(field) != value
        }
        report.update(
            transcript=first["turn"]["transcript"],
            actual=actual,
            mismatches=mismatches,
            fields_matched=len(expected) - len(mismatches),
            fields_total=len(expected),
            reply=first["turn"]["reply"],
            spoken_response=playable(first),
            audio_error=first.get("audio_error"),
        )
        report["fixture_passed"] = not mismatches and report["spoken_response"]
        if correction_audio is None:
            report["correction"] = {
                "passed": False,
                "error": "Correction audio unavailable",
            }
            return report

        second = post(
            client,
            "/turn",
            {
                "audio_base64": base64.b64encode(correction_audio).decode("ascii"),
                "history": [first["turn"]],
            },
        )
        corrected = second["turn"]["entry"]
        unrelated_preserved = all(
            corrected[field] == actual[field]
            for field in ("customer_name", "products", "total", "currency")
        )
        expected_remaining = (
            actual["total"] - CORRECTED_PAID if actual["total"] is not None else None
        )
        correction_passed = (
            corrected["paid"] == CORRECTED_PAID
            and expected_remaining is not None
            and corrected["remaining"] == expected_remaining
            and unrelated_preserved
            and playable(second)
        )
        report["correction"] = {
            "passed": correction_passed,
            "transcript": second["turn"]["transcript"],
            "actual": corrected,
            "expected_paid": CORRECTED_PAID,
            "expected_remaining": expected_remaining,
            "unrelated_fields_preserved": unrelated_preserved,
            "reply": second["turn"]["reply"],
            "audio_error": second.get("audio_error"),
        }
        report["passed"] = report["fixture_passed"] and correction_passed
    except (httpx.HTTPError, OSError, ValueError, KeyError, RuntimeError) as exc:
        report["error"] = str(exc)
    finally:
        report["elapsed_seconds"] = round(time.monotonic() - started, 2)
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default="http://127.0.0.1:8765")
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        print(
            json.dumps(
                {"passed": False, "error": "Install ffmpeg for audio evaluation."}
            )
        )
        return 1
    dataset = json.loads(GROUND_TRUTH.read_text())
    report: dict[str, Any] = {
        "dataset_id": dataset["dataset_id"],
        "comparison": "exact, no text normalization",
        "correction_source": "synthetic Arabic speech, not an original fixture",
        "correction_text": CORRECTION,
        "passed": False,
    }
    with httpx.Client(base_url=args.url, timeout=360) as client:
        try:
            config = client.get("/config")
            config.raise_for_status()
            report["models"] = config.json()
        except httpx.HTTPError as exc:
            report["error"] = f"Probe configuration unavailable: {exc}"
            print(json.dumps(report, ensure_ascii=False, indent=2))
            return 1
        correction_audio = None
        try:
            spoken = post(client, "/speak", {"text": CORRECTION})
            correction_audio = convert_audio(
                base64.b64decode(spoken["audio_base64"], validate=True), to_webm=True
            )
        except (
            httpx.HTTPError,
            ValueError,
            KeyError,
            RuntimeError,
            subprocess.SubprocessError,
        ) as exc:
            report["correction_error"] = str(exc)
        results = [
            evaluate_case(client, case, correction_audio)
            for case in dataset["test_cases"]
        ]
    report["cases"] = results
    report["fixtures_evaluated"] = sum("mismatches" in case for case in results)
    report["fixtures_blocked"] = len(results) - report["fixtures_evaluated"]
    report["fixtures_passed"] = sum(
        bool(case.get("fixture_passed")) for case in results
    )
    report["corrections_passed"] = sum(
        bool(case.get("correction", {}).get("passed")) for case in results
    )
    report["passed"] = all(case["passed"] for case in results)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
