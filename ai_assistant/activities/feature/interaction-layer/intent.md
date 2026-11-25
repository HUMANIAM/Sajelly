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

Demonstrate one complete tap-controlled voice interaction: the speaker records and sends a customer note, waits for Sajelly to process it, taps Play to hear the response, then corrects the note by speaking again or manually editing it, or taps Confirm to accept the reviewed information.

For this first experiment, confirmation **does not save** a record.

## Scope

**Include in the first interaction slice**

- For a returning user who is already recognized, the initial screen shows only the full **سجّلي** logo, one large microphone button, and **اضغط عشان تبدأ التسجيل**. Do not show a greeting, extra “اتكلم” label, empty note, Edit Note, or Confirm. This specifies the returning-user experience; registration is not part of this experiment.
- The user taps the microphone to **Record** an Egyptian Arabic entry (including information read aloud from a handwritten notebook). While recording, the same main button changes to **Send**. Tapping it again submits the recording. Changing between states requires tapping; the recording is not automatically sent by silence or a spoken command.
- After Send, show a separate **Processing** state while waiting for the model. No reply or confirmation may appear before processing succeeds. A failure must be visible and must not be presented as a successful reply.
- When ready, show the user's information as **structured, human-readable ledger content**: customer name, products, dimensions, quantities, unit prices, and individual payments in the original sequence. Do not invent missing details or announce calculated totals unless requested.
- The same main button changes to **Play / Replay**. The user must tap it to hear Sajelly's response. There is no automatic playback. Once the response has been played, show **Correct** and **Confirm** beside the replay control.
- **Correct** initiates a new spoken correction. Tap to start recording and tap to send; carry the existing note context to the voice service, update only the corrected details, and return to Processing → review → Play. There is no automatic barge-in or voice-triggered transition.
- Once a note exists, provide a secondary **Edit Note / تعديل الملاحظة** action so the user can edit the proposed note manually instead of speaking. It must not appear before a note exists. Any manual edit requires reviewing the updated note again before confirming.
- **Confirm** is exclusively manual: tap Confirm after reviewing the latest response. Spoken confirmation cannot confirm a note. The father is the final reviewer even when a customer is present. In this first experiment, confirmation means “the note is correct,” **not** “the note has been saved.”

**Exclude from this slice**

Database persistence, retrieving saved records, customer identity management, access control, draft recovery, and the broader customer/payment workflow. These remain part of Sajelly's longer-term product goal, not prerequisites for testing the interaction.

This first experiment is distinct from the existing [Speech Entry backend intent](../speech-entry/intent.md), which captures a broader future workflow; it does not silently replace that work.

## Completion conditions

The following are **planned demonstrations**, not completed test results.

1. Open Sajelly as a recognized user and verify the screen shows only the complete **سجّلي** logo, microphone button, and **اضغط عشان تبدأ التسجيل**; there is no greeting or edit control.
2. Tap Record, dictate the “رضا الأصفر” example with two ovens of ١٠٠ × ٨٠ at ٦٥٠٠ EGP each, two ovens of ٧٠ × ٦٠ at ٤٥٠٠ EGP each, and three payments of ٢٠٠٠, ٢٥٠٠, and ٢٠٠٠ EGP. Tap the same button, now Send, to finish recording.
3. Verify Processing is displayed while the model responds. Once ready, verify the output is structured, human-readable content with all items and individual payments preserved. The main button becomes Play and does not start audio automatically.
4. Tap Play, then tap Correct and record the correction “لأ، ألفين ونص.” Send it. Verify only the intended payment is changed, review the revised content, and play it again.
5. Once the note exists, use Edit Note for one manual change; verify that the updated proposal requires another review and that Edit Note was not visible on the opening screen.
6. Tap Confirm after review. Verify saying “confirm” has no effect and the response never claims the note was saved.

## Open questions

- Exact visual design and state colors belong to frontend design review; the button transitions above are the behavioral contract.
- Model, audio transport, and conversation-state handling are engineering choices during implementation, not additional product questions for this intent.

## References

- [Speech Entry product context](../../../../docs/product_definition.md#speech-entry)
- [Existing broader Speech Entry intent](../speech-entry/intent.md)
- [Shared Intent Guide](../../../guides/intent.md)

## Changeset intentions

| PR slice | Vertical outcome | Dependency | Reviewer focus |
| --- | --- | --- | --- |
| Interaction Layer intent (this PR) | Agree a narrow, reviewable first voice experience without implementation | none | Confirm the approved contributor intent is preserved, and the first experiment does not imply saving or unrelated features |
| Interaction Layer implementation (future activity) | Demonstrate browser → voice service → browser, correction and confirmation | Approved interaction intent | Real voice behavior, interruption, response timing and evidence against the example |
