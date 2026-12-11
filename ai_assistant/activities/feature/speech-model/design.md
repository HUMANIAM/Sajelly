# Speech Model — Low-Level Design

| Field | Value |
|---|---|
| Role | Senenmut — Designer |
| Creation date | 2026-12-11 |

## 🎯 Contribution

Refine the approved architecture and recover the existing #127 contracts rather than redesigning the capability.

## 🤝 Handover to Contributor and Reviewer

Review the proposed unified understanding operation, independent current note and previous reply, and lossless Decimal amounts first. The old function schema described only a draft; the proposed return_answer envelope also includes the reply, avoiding a second provider call or assuming message content accompanies tool calls. This protocol choice needs real-provider evidence in realization.

Retain the scripted stub; no storage tables or old decoder recovered. Keep language explicit for speech and initially support the existing model/voice defaults. Proposed timeout is 60 seconds; confirm it rather than treating it as a product requirement. The first release handles only ar-EG/EGP; a spoken currency conflict and the later financial clarification workflow remain for the Analyst.

Existing provider documentation supports audio Chat Completions and function calls; live model/voice compatibility, response shape, fidelity, MP3 validation and recognition quality are unverified. Walkthrough: a question with no draft carries the previous reply into the next call; a correction returns a whole note; fractional and overpaid values remain unchanged; malformed responses fail; blank speech is rejected before invocation.

The legacy backend overview, HTTP and storage diagrams contain pre-refinement contracts. The new Speech Model document owns this capability; other sections remain for their own tasks. No production code, tests, or requirements changed.

## 📦 Engineering artifacts

- [Speech Model low-level design](../../../../backend/docs/design/speech_model.md)
- [Merged architecture](../../../../docs/architecture/speech_model.md)
- [Recovered #127 contracts](https://github.com/HUMANIAM/WebAcademy/tree/4e2decc0b232cddda6fb54c79adacb86ca5a085c/Sajelly/backend/src/speech_entry)

## 🔗 PR

[#162](https://github.com/HUMANIAM/WebAcademy/pull/162) — first design round; contributor and independent review requested.
