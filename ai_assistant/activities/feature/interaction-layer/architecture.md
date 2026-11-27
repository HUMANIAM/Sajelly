# Sajelly — Interaction Layer Architecture Handoff

**Status:** Proposed — awaiting architecture review.  
**Inputs:** [Feature intent](intent.md) · [Approved product scope](product.md) · [Analysis](analysis.md).  
**Review correction:** [Approved engineering communication intent](../../doc/engineering-knowledge-and-communication/intent.md) (PR #91).

## Contribution

Updated the authoritative [Speech Entry architecture](../../../../docs/architecture/README.md) to distinguish the first delivery from the full target. The [interaction-layer architecture](../../../../docs/architecture/interaction-layer.md) owns the first-slice structure, responsibility allocation, runtime collaboration and architectural rationale.

The workshop owner needs to experience the voice-entry loop before investing in durable records and recovery. During review, the contributor narrowed processing to a blocking wait with Cancel/Discard, excluded VOICE-006 recovery, and clarified that playback is a short spoken summary separate from the structured note. We keep the full target intact rather than weaken its persistence and recovery contracts. The temporary Confirm action must not be confused with saving a record.

The original PR kept these decisions only in this handoff. Applying PR #91 moves the architectural knowledge to its owning project documentation so a future maintainer can find it without reconstructing this activity.

## Open items

| Owner | Finding / next action |
| --- | --- |
| Contributor / Intent Reporter | The [feature intent](intent.md) is still awaiting approval and predates the approved Pause/Resume and spoken-only correction scope. Reconcile and present the complete revised intent for approval before downstream engineering. This documentation correction is authorized by the approved PR #91 intent; it is not approval of the feature intent. |
| System Analyst | Add the agreed review-only Confirm acceptance condition to the owning requirements, preserving DRAFT-005. The contributor agreed to the temporary message: «تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.» See [analysis](analysis.md#remaining-requirement-work-and-handoff). |

## Next engineer — Designer

After the open items and architecture review are resolved, use the [responsibility allocation](../../../../docs/architecture/interaction-layer.md#responsibility-allocation) and [runtime collaboration](../../../../docs/architecture/interaction-layer.md#runtime-collaboration) to define implementable contracts and state transitions. Follow the requirements selected in [analysis.md](analysis.md#applicable-requirements); do not design deferred persistence or recovery.

Review the architecture against those inputs and the target architecture. This is documentation work; runtime behavior has not been verified.
