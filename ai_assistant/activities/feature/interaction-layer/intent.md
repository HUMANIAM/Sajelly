# Interaction Layer — voice-first ledger review

**Status:** Proposed for contributor and Product Engineer review.

## Intent

I want an application that helps me record customer orders and payments using my voice instead of writing everything in a notebook.

I want to speak naturally in Egyptian Arabic. The application should understand what I said and read the information back like a ledger, so I can check it and correct mistakes.

Eventually, I want to store confirmed records and retrieve them when needed.

## Basis for the intent

The contributor has worked alongside his father in the workshop and personally written ledger notes for him. These first-hand observations are the primary source for how Sajelly should listen, read back, accept corrections, and seek confirmation; this is not a hypothetical user persona.

The contributor has also tried ledger examples through ChatGPT Voice and reports that the interaction worked well. Those exploratory trials and the existing example cases inform this first experiment, but they are **not** evidence that Sajelly itself has passed an implementation test.

Do not repeat discovery interviews as a prerequisite. Revisit the father only for a specific unresolved question or to validate the working prototype.

## Category

`feature`

## Expected outcome

Demonstrate one complete voice interaction: the speaker enters a customer note, Sajelly reads it back briefly, accepts a spoken correction, and receives explicit confirmation that the note is accurate.

For this first experiment, confirmation **does not save** a record.

## Scope

**Include in the first interaction slice**

- The speaker dictates a note in Egyptian Arabic, with natural pauses. Sajelly returns the note in a concise, ledger-like voice response, not a chatty explanation.
- Preserve what was said: customer name, items, dimensions, quantities, unit prices, and the sequence of individual payments. Do not invent fields or calculate totals unless requested.
- End the speaker's turn after a configurable silence interval. Start testing with **3 seconds**; response delay is a **per-user preference** in the product, not a model instruction.
- Allow the speaker to interrupt Sajelly's read-back. Playback stops, the correction is heard, and only the affected part of the note changes.
- The father is the person who confirms the note, even when a customer is present and listening. Confirmation here means “the note is correct,” not “save it.”

**Exclude from this slice**

Database persistence, retrieving saved records, customer identity management, access control, draft recovery, and the broader customer/payment workflow. These remain part of Sajelly's longer-term product goal, not prerequisites for testing the interaction.

This first experiment is distinct from the existing [Speech Entry backend intent](../speech-entry/intent.md), which captures a broader future workflow; it does not silently replace that work.

## Completion conditions

The following are **planned demonstrations**, not completed test results.

1. In a browser, speak the “رضا الأصفر” example with two ovens of ١٠٠ × ٨٠ at ٦٥٠٠ EGP each, two ovens of ٧٠ × ٦٠ at ٤٥٠٠ EGP each, and three payments of ٢٠٠٠, ٢٥٠٠, and ٢٠٠٠ EGP.
2. After the configured silence interval, Sajelly reads back the captured note clearly in Egyptian Arabic, grouping repeated products by quantity while preserving all three payment entries.
3. Interrupt the read-back with a correction such as “لأ، ألفين ونص.” Sajelly stops speaking and corrects the intended payment without changing unrelated details.
4. Confirm the corrected note by voice. Sajelly acknowledges the confirmation without claiming that anything was saved.
5. Demonstrate that the silence interval can be configured for the interaction; test the initial 3-second value with real speech and record whether it cuts off a natural pause.

## Open questions

- The product calls for a persistent preference per user. How to identify users and persist that preference belongs to later design; the first demonstration only needs a supplied configuration value.
- Model, audio transport, and turn-detection mechanism are engineering choices to evaluate during implementation, not additional product questions for this intent.

## References

- [Speech Entry product context](../../../../docs/product_definition.md#speech-entry)
- [Existing broader Speech Entry intent](../speech-entry/intent.md)
- [Shared Intent Guide](../../../guides/intent.md)

## Changeset intentions

| PR slice | Vertical outcome | Dependency | Reviewer focus |
| --- | --- | --- | --- |
| Interaction Layer intent (this PR) | Agree a narrow, reviewable first voice experience without implementation | none | Confirm the approved contributor intent is preserved, and the first experiment does not imply saving or unrelated features |
| Interaction Layer implementation (future activity) | Demonstrate browser → voice service → browser, correction and confirmation | Approved interaction intent | Real voice behavior, interruption, response timing and evidence against the example |
