# Interaction Layer — Backend Design Handover

**Task:** [TASK-015](task.md)

The Designer's handover for the speech-entry backend. The design itself is project documentation; this file links it to the activity and records how it was reached.

## Upstream

- [Intent](../intent.md) and [product scope](../TASK-014-approve-realization-inputs/product.md)
- [Analysis](../TASK-014-approve-realization-inputs/analysis.md#applicable-requirements): the in-scope requirements
- [Architecture handoff](../TASK-014-approve-realization-inputs/architecture.md#open-items): three design items routed here
- [Interaction Layer architecture](../../../../docs/architecture/interaction_service.md)

## Downstream

- **[Backend design](../../../../backend/docs/design/README.md):** physical and logical structure, the HTTP contract and test locations
- **Decisions:** [one audio model](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md), [recording checks](../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md), [temporary proposals](../../../../docs/architecture/adrs/drafts/temporary-proposals.md)
- **Diagrams:** [classes](../../../../backend/docs/design/diagrams/speech-entry-classes.puml) and [sequence](../../../../backend/docs/design/diagrams/speech-entry-sequence.puml). The Contributor renders the images.
- **Code contracts:** the modules in [`src/speech_entry/`](../../../../backend/src/speech_entry/), each public API documented, with no behavior yet

Each item routed here has its answer in the design:

| Item | Answer |
| --- | --- |
| Cancellation without a cancel operation (architecture) | [Temporary proposals](../../../../docs/architecture/adrs/drafts/temporary-proposals.md) |
| Lifetime of temporary proposal state (architecture) | [Temporary proposals](../../../../docs/architecture/adrs/drafts/temporary-proposals.md) |
| Duration checked on the server (architecture) | [Recording checks](../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md) |
| How the spoken summary is produced (epic) | [One audio model](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md) |
| What a malformed function call does (epic) | [One audio model](../../../../docs/architecture/adrs/voice-invocation/single-audio-model.md) |
| Which folders hold each test level (epic) | [Verification](../../../../backend/docs/design/README.md#5-verification) |

## Contributor's decisions

Agreed in the review of #105 on 2026-11-30. The design starts from the `/turns` contract agreed in #82 and replaces it.

| Question | Answer |
| --- | --- |
| How is the API shaped? | Three endpoints on a proposal resource: create, correct, speak. The audio model mirrors them. |
| Is speech produced with every response? | No. Speech is a separate action the user triggers, so no audio is produced that the user may not need. `/speak` returns the audio itself. |
| What does a clarification return? | The reply asks about the unclear detail and can accompany a whole updated note. A changed note advances the revision. The user can answer with a new correction. |
| What does an unknown proposal return? | 404. 409 means only a stale revision. |
| What happens when the real model has no API key? | The server refuses to start and logs why. A misconfigured deployment is an operational failure to investigate, not a per-request 503 (2026-12-01, review of #115). |
| How are failures explained? | A human message in Egyptian Arabic, filled in with context, written by the backend without a model call. Malformed requests (400) say plainly that the problem is ours. |
| Should the client send WAV or MP3 instead of WebM, to avoid the conversion? | No. WebM keeps uploads small on mobile and uses the browser's own recorder; the conversion stays one step in the backend ([recording checks](../../../../docs/architecture/adrs/voice-invocation/server-side-recording-checks.md)). |
| Does the backend tolerate a recording slightly over 240 s? | No. It judges only what it receives; tolerance is the client's concern. |
| How does a correction change the note? | The model returns the whole note, and it replaces the last revision. |
| Must the spoken summary match the note word for word? | No. It helps the user check the note. |
| Where does the design live? | With the component: `backend/docs/design/` holds the backend design and its diagrams, the decisions are ADRs, and the contracts are documented in the code. This activity file is the handover. |
| What is the customer's name called? | `customer_name`, in the code and in the HTTP response: a bare `name` leaves the reader asking whose. |

## Assumptions to confirm

- The wording of the failure messages in [the HTTP contract](https://github.com/HUMANIAM/Sajelly/blob/6ea558599e046d0e9891b8d3ecf2c1ef4f63c60e/backend/docs/design/README.md#4-http-contract) is product copy awaiting the Contributor's approval.
- DRAFT-003 now rests on the model keeping unrelated details and on the user's review. Only the real-provider tests can show it.
- SALE-002's limits and SALE-003's inconsistency report are not realized in this slice ([analysis](../TASK-014-approve-realization-inputs/analysis.md#changes-and-exclusions)).
- The provider facts come from #70's feasibility note and the [experiment](../TASK-014-approve-realization-inputs/experiments/README.md) (merged in #69).

## Carried from earlier PRs

| From | Item | Where it went |
| --- | --- | --- |
| #57 | `AudioModel.respond` and `AudioInput` | The provider contract, split into `propose`, `correct` and `speak`. The read tools are dropped: the slice has no stored records to read. |
| #57 | `FakeAudioModel` (scripted, records requests) | The provider contract; written in TASK-016 |
| #57 | `stated_remaining` | The proposal rules |
| #57 | `ConversationSale` | `Proposal{id, revision, …}`; `session_id` is replaced by the proposal resource and its revision |
| #57 | OpenAI notes | The provider decision |
| #57 | `pyproject` `packages.find` | Physical structure; applied in TASK-016, leaving out test packages |
| #57 | `src/voice_entry/` and `src/adapters/audio_model/` | One `src/speech_entry/` package |
| #57 | `repo.py` | Dropped: nothing is stored durably |
| #57 | طارق حسين example | The design's example |
| #57 | `Customer` and `Sale`; `TextCorrection`; `issues`; Confirm saves | Dropped or deferred: nothing is saved, correction is by voice only, and there is no `issues` list ([analysis](../TASK-014-approve-realization-inputs/analysis.md#changes-and-exclusions)) |
| #62 | TC-VOICE-003-01, -03, -04 and -06 | TASK-016, reworded to the flat note. A clarification returns 200. If only the reply changes, it keeps the current revision. |
| #62 | TC-VOICE-003-02 (resume) and -05 (typed correction) | Dropped: out of the slice; the verification report lists them as unverified |
| #68 | Colocated test layout, pytest configuration, test locality | The design's verification section; the guide and configuration change in TASK-016 |
| #69 | Experiment facts: WAV/MP3 input, pipeline accuracy | The provider decision |
| #70 | Feasibility note | The provider decision |
| #70 | Component, system and real-provider scenarios | TASK-016, re-keyed from SE-001…SE-007 (not on `main`) to VOICE-001, -003, -005 and -007, DRAFT-002 and -003; the 180 s limit becomes 240 s |
| #70 | SE-007 reporting rules | The Tester's handover below; reported in TASK-017 |
| #70 | Typed-edit scenarios (TC-SE-003-01…04), conflicting amounts (TC-SE-003-05), the manual test page | Dropped: typed correction and amount reporting are out of the slice, and the frontend path replaces the page |

## Next engineers

**Tester (TASK-016):**
- Apply the test locations from the [design's verification section](../../../../backend/docs/design/README.md#5-verification): pytest discovers `src` and `test` with `--import-mode=importlib`, coverage and Bandit skip `src/**/test`, and packaging leaves out the test packages. The [quality gates guide](https://github.com/HUMANIAM/Sajelly/blob/e2ffd126cc12f7a1bd9030a2b4b1c020807b6847/ai_assistant/guides/quality_gates.md#where-the-gates-are-defined) links to that section rather than describing the layout.
- **Real-provider reports** follow #70's SE-007 rules:
  - For each fixture, show the actual and expected fields, every exact mismatch, the model configuration and any failure, kept apart from fake-based tests.
  - Expected values never reach the model.
  - A run without a key reports the accuracy as unverified, not passed.
- **Fixture keys:** the fixtures use the contract's names, `customer_name` and `remaining`; the Contributor chose on 2026-12-01 to rename them rather than map them. The scorer applies no normalization.

**Implementer (TASK-017):**
- Re-check the provider facts against the provider's current documentation before writing the adapter.
- Remove the coverage exclusion of `raise NotImplementedError` from `pyproject.toml` once every contract has behavior. It exists only for the design phase, and would otherwise hide a real unimplemented path.

**Frontend Designer (TASK-018):**
- Reference the design's HTTP contract.
- Show `detail` as it is, and give each failure status a fixed, pre-voiced clip.
- Keep recordings within 240 s.
- Speak a clarification through `/speak`, like any summary.
