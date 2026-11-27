# Sajelly — Interaction Layer Architecture Handoff

**Status:** Proposed — awaiting architecture review.  
**Inputs:** [Feature intent](intent.md) · [Approved product scope](product.md) · [Analysis](analysis.md).  
**Review correction:** [Approved engineering communication intent](../../doc/engineering-knowledge-and-communication/intent.md) (PR #91).

## Contribution

The [system architecture](../../../../docs/architecture/README.md) references the [Interaction Layer component architecture](../../../../docs/architecture/interaction-layer.md). The component document describes the system; this handoff records the scope, rationale, review and remaining work.

The workshop owner needs to experience the voice-entry loop before investing in durable records and recovery. During review, the contributor narrowed processing to a blocking wait with Cancel/Discard, excluded VOICE-006 recovery, and clarified that playback is a short spoken summary separate from the structured note. We keep the full target intact rather than weaken its persistence and recovery contracts. The temporary Confirm action must not be confused with saving a record.

The first delivery uses one client and one backend, without a database, authentication, durable recording storage, recovery, or the persistent confirmation path. Reuse existing component boundaries rather than create services; temporary state is sufficient to evaluate the interaction. The broader architecture and its ADRs are not being approved or implemented by this change. Cancellation is an application guarantee, not a guarantee of external provider deletion or avoided charges.

**Review learning:** The original PR kept architecture only in the activity. The next revision moved it into project documentation but retained review status, delivery terminology and handoff commentary. The contributor clarified that project documentation describes the component itself, not the human–AI collaboration. Review status, delivery scope and open work belong in the activity and PR; the system architecture is a reference, not a second narrative about the activity.

## Open items

| Owner | Finding / next action |
| --- | --- |
| Contributor / Intent Reporter | The [feature intent](intent.md) is still awaiting approval and predates the approved Pause/Resume and spoken-only correction scope. Reconcile and present the complete revised intent for approval before downstream engineering. This documentation correction is authorized by the approved PR #91 intent; it is not approval of the feature intent. |
| System Analyst | Add the agreed review-only Confirm acceptance condition to the owning requirements, preserving DRAFT-005. The contributor agreed to the temporary message: «تمت مراجعة البيانات بنجاح. خاصية حفظ البيانات هتكون متاحة في الإصدار القادم.» See [analysis](analysis.md#remaining-requirement-work-and-handoff). |

## Next engineer — Designer

After the open items and architecture review are resolved, use the [component responsibilities](../../../../docs/architecture/interaction-layer.md#responsibilities) and [component interactions](../../../../docs/architecture/interaction-layer.md#component-interactions) to define implementable contracts and state transitions. Concrete interfaces, temporary state placement, provider selection, summary synthesis timing and audio reuse remain design decisions. Use non-sensitive fixtures until data-handling safeguards are established. Follow the requirements selected in [analysis.md](analysis.md#applicable-requirements); do not design deferred persistence or recovery.

Review the architecture against those inputs and the target architecture. This is documentation work; runtime behavior has not been verified.
