# Speech Entry experiment

Record one customer, receive a spoken reply, and correct the same conversation by
voice. This standalone local probe belongs to the Speech Entry activity; it does
not change or require Sajelly's production backend. Conversation state stays in
browser memory. Original recordings and converted model input are saved locally
for debugging; there is no database, draft persistence, or confirmation action.

## Run

From the repository root:

```bash
cd Sajelly/planning/epics/EPIC-002-interaction-layer/TASK-014-approve-realization-inputs/experiments
python3.11 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
read -rsp "OpenAI API key: " OPENAI_API_KEY
export OPENAI_API_KEY
.venv/bin/python -m uvicorn app:app --host 127.0.0.1 --port 8766
```

Enter the key at the hidden prompt, then run the remaining commands in that same
terminal. Open <http://127.0.0.1:8766> in Firefox or Chrome, allow the microphone,
click **Record**, speak, then **Stop and send**. Click **Replay response** to
listen and **Record correction** to continue the same conversation. Leave the
terminal open; stop the server with Ctrl+C. The key stays on the server.

Install `ffmpeg` if it is not already available. GPT Audio accepts WAV or MP3;
the probe converts WebM capture into MP3. You can also upload WebM, WAV, or MP3.
Recording stops after 180 seconds and submissions are limited to 25 MB. This
probe does not certify media duration or fully validate codecs. Keep it bound to
loopback: this experiment has no authentication.

The default **GPT Audio** mode calls `gpt-audio-1.5` once with input audio, system
instructions, prior input recordings, and prior reply text. The response contains
spoken MP3 and its reply text, without a structured entry. Replay plays the same
returned audio without another API call. `OpenAIProvider.audio_to_audio()` accepts
`AudioInput(data=<base64>, format="wav" | "mp3")`, a system instruction, and optional
history. `POST /audio-turn` additionally accepts WebM and an optional
`system_instruction`. The default instruction requests Egyptian Arabic spoken
review, contextual corrections, and clarification of uncertain information.

The selectable **Transcribe → interpret → speak** mode uses `gpt-transcribe`,
`gpt-4.1-mini`, and `gpt-4o-mini-tts` and displays the six-field fixture entry.
**Retry speech** in this mode regenerates only the existing reply, preserving the
successful turn. **Retry recording** resubmits a failed recording. Switching modes
or **New conversation** clears browser context; reloading does the same.

Environment overrides: `SPEECH_AUDIO_MODEL`, `SPEECH_TRANSCRIBE_MODEL`,
`SPEECH_ENTRY_MODEL`, `SPEECH_TTS_MODEL`, and `SPEECH_VOICE` (default `coral`).
The small Speech API pipeline is intentionally experimental: its default TTS
model is scheduled to shut down January 6, 2027. See the official
[audio-chat](https://developers.openai.com/api/docs/guides/audio-chat-completions),
[transcription](https://developers.openai.com/api/docs/guides/speech-to-text), and
[synthesis](https://developers.openai.com/api/docs/guides/text-to-speech) guides.

## Inspect a recording

Each accepted original is saved unchanged before model processing under
`recordings/<unique-id>.<format>`. For native WebM requests the exact converted
model input is also saved as `<unique-id>.model.mp3`. Absolute paths appear in the
probe and response, including processing failures. The separate input player
lets you listen to what the browser captured. Saving failure prevents forwarding.
Recordings remain after refresh, reset, and server restart; delete them manually
when finished. They, credentials, environments, and tool caches are ignored by Git.

Logs identify the failed stage, specific response error, model, upstream status,
and provider request ID. Transcription distinguishes empty speech, missing text,
wrong types, and invalid JSON. Speech-generation failure is logged even if a
usable entry is returned with HTTP 200. Logs exclude recordings, transcripts,
customer entries, and API keys.

## Evaluate and check

With the probe running, use another terminal in this folder:

```bash
.venv/bin/python -m evaluate --url http://127.0.0.1:8766
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
.venv/bin/python -m mypy
```

The evaluator uploads the four original recordings referenced by the existing
[ground truth](../../../../../backend/test/data/voice_entry/audio_transcript.json)
and scores the original `/turn` pipeline. Expected values go only to the scorer,
not the models. Comparison is exact, including name spelling, product ordering,
whitespace, and dimension notation. No expected fields or normalization rules
are invented. It prints JSON with transcripts, differences, decodable audio,
model configuration, elapsed time, and blocked cases.

A separate synthetic Arabic payment correction is sent as a second recording in
each conversation. It checks the corrected payment, recalculated remainder, and
preservation of other interpreted fields. This checks continuity relative to the
first interpretation, not whether that initial interpretation was correct. Exit
status is zero only when all fixture and correction checks pass. Live evaluation
uses paid API calls. It does not measure native GPT Audio extraction accuracy.

## Review and evidence

One PR slice: **standalone Speech Entry experiment**. Outcome: recording → spoken
response → contextual voice correction, with independent fixture evaluation.
Depends On: none. Start with this guide, then `app.py`, `probe.html`,
`evaluate.py`, and the moved tests. There are no production backend, CI
configuration, product requirement, or planning-policy changes in this slice.

The browser turn list is authoritative conversation context; entry text and audio
are snapshots of its latest successful turn. Controls serialize requests. Failed
processing preserves previous turns; failed synthesis preserves the interpreted
entry. Repetition may succeed without changing entry state. Client history is
untrusted and carries no business-write authority. Provider invocation has no
confirmation or database capability. Review missing/empty/stale input, contextual
corrections, save/conversion/provider failures, and replay without mutation.

Before relocation, 12 backend tests passed, including the seven experiment
checks now under `tests/`. Controlled HTTP verification also covered native
request shape, custom instructions, real WebM conversion, exact model-input
bytes, correction history, malformed output, diagnostic paths, and save failure.
Chromium exercised microphone capture, playback, retry/reset, and native manual
replay without another model call. Firefox microphone capture was not reproduced
locally; the contributor reported the native mode working after stopping a
competing Linux microphone listener.

A funded-server pipeline evaluation processed all four recordings and all four
synthetic corrections with decodable responses. All correction checks passed;
none of the initial entries exactly matched ground truth (financial/name loss
and product wording/dimension differences). These accuracy failures remain visible;
this experiment does not claim complete Voice Interaction acceptance. Native
live calls from the tool session were blocked by its API key's exhausted credits.
Independent engineering review remains pending. Production CI does not discover
this standalone experiment; its local verification commands are listed above.

After relocation, all seven experiment tests pass in a newly created local
environment, as do Ruff and strict mypy. Fixture discovery resolves the existing
four recordings. Chromium rechecked the relocated probe's WebM conversion,
saved input paths, manual replay of the exact response without an API call,
contextual correction, and mode reset. This is local experiment verification;
the repository CI gates continue to check the unchanged production backend.
