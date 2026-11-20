# Provider invocation outside business authority

**Status:** Proposed for engineer review.

**Requirements:** [VOICE-001–VOICE-007](../../../requirements/voice_interaction.md), [DRAFT-003](../../../requirements/drafts.md#draft-003--apply-corrections-to-a-draft), [DRAFT-005](../../../requirements/drafts.md#draft-005--confirm-reviewed-draft), and [SALE-003](../../../requirements/sales.md#sale-003--financial-consistency).

## Context

The interpreter may misunderstand a customer or amount, finish late, or fail after audio is already stored. Spoken feedback is required, but successful speech delivery is a different outcome from a successful business save.

## Decision

Use backend-owned adapters for transcription, interpretation, and speech synthesis. One provider may implement several capabilities; these are logical boundaries, not a requirement for three vendors or services.

Before provider invocation, validate access and recording constraints and persist the submission identity, recording reference, intended draft, and base revision. Supply only relevant draft and conversation context. Include original stated values and unresolved issues where needed; never send access keys or give a provider a database or confirmation capability.

Interpretation returns candidate field changes, targeting uncertainty, or clarification needs. Draft Service validates and conditionally applies them through the shared customer and sale rules. A stale result stays attached to its original submission and cannot silently overwrite newer corrections or another selected draft. An empty or unchanged result does not claim an applied correction.

Retry the same logical submission under its original identity. Reusing that identity with different audio or intent is rejected; an intentionally new recording receives a new identity. Provider calls and retries run outside the confirmed-write transaction.

Readback and repetition render a server review bundle. Store enough association between that bundle and its synthesized audio to avoid presenting old audio as a newer reviewed version. A changed draft needs renewed review; successful synthesis never confirms it.

Distinguish invalid media, unclear speech, provider failure, and business conflict. Preserve acknowledged uploads and known information when processing fails. Report text-to-speech availability separately: after a committed save, a speech-delivery retry replays feedback from the receipt rather than saving again.

## Alternatives and consequences

Allowing an agent's tool request to write business records conflates interpretation and authority. Keeping state solely in a provider conversation loses cross-session recovery and permits stale targeting. Returning audio without structured versioned state prevents reliable visual review and confirmation.

The staged approach adds explicit context and result contracts but permits provider substitution, deterministic domain checks, and isolated failure recovery. Provider/model choice and speech accuracy require evaluation against approved fixtures; this decision does not infer missing structured-name expectations or establish recognition quality.

## Review focus

Consider a pronoun with no clear target, multiple customers in one recording, a delayed response after a newer correction, a changed draft while readback is generated, and synthesis failure after a successful save. In each case, distinguish preserved evidence, applied draft changes, confirmed business state, and delivered feedback.

[Architecture](../../README.md#review-and-speak)
