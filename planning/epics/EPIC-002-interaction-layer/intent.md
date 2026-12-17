# Sajelly — Voice Interaction for Ledger Review

**Author:** Ibrahim  
**Category:** `feature`  
**Date:** 2026-11-28 (reconciled with the approved [product scope](TASK-014-approve-realization-inputs/product.md); first drafted 2026-11-25)

## Intent

Sajelly enables a workshop user to dictate customer orders and payments in natural Egyptian Arabic, including entries read aloud from a handwritten notebook. It organizes what was said into a clear ledger note that the user can read or hear, correct by speaking if needed, and explicitly confirm.

The experience should be simple enough to use with a small number of controls, without requiring the user to manage a conversation or learn a complicated interface. Nothing is sent, played or confirmed automatically, and a recording is never lost without the user choosing to discard it.

## Scope

**In:**
- **Opening screen:** it shows the complete **سجّلي** name, one prominent microphone button, and **اضغط عشان تبدأ التسجيل**. No note, correction or confirmation actions appear before a note exists.
- **Recording:** the user taps the microphone to start speaking.
  - **Pause** keeps what was recorded. The user can then **Resume** or **Send**. Pausing never sends.
- **Recording limit:** a recording can hold up to four minutes of speech; paused time does not count.
  - At the limit, recording pauses by itself and offers **Send** or **Restart**. Nothing is sent automatically.
  - **Restart** first warns that the recorded speech will be lost and asks the user to confirm or cancel.
- **Processing:** after Send, Sajelly shows that it is processing while the user waits.
  - The user can **Cancel** the wait. The request and its recording are then discarded, and Sajelly says so.
- **Review:** the response presents the customer details as a readable ledger note: the customer's name, the products, and the amounts. Sajelly does not invent missing information.
  - **Play / Replay** reads a short spoken summary of the note, only when the user taps it.
- **Correction:** the user selects **Correct** and speaks the correction. Only the intended details change, and the updated note and its spoken summary are presented again.
- **Confirm:** the user confirms the reviewed note by tapping the confirmation button.
  - In this first interaction, confirming means the note is correct, not that it has been saved.
  - Sajelly says the review succeeded and that saving comes in a later release, then returns to the opening screen.

**Out:**
- Reading handwriting directly from images or photos; the person reads the notebook aloud.
- Correcting by typing or manually editing the note.
- Saving records to a database, retrieving past records, account management, and unfinished-draft recovery.
- Automatic sending, automatic playback, changing controls by voice, or confirming by spoken command.

## Completion conditions

1. On opening Sajelly, the user sees only the complete **سجّلي** name, a microphone button, and **اضغط عشان تبدأ التسجيل**.
2. Recording in Egyptian Arabic:
   - The user can record an entry, pause it, and resume it without losing what was already said.
   - They can send it while paused.
   - A recording that reaches four minutes pauses and waits for the user's choice instead of being sent or lost.
   - Restarting discards the recording only after the user confirms.
3. While waiting, the user can tell that Sajelly is working and does not mistake the wait for a completed response. They can cancel, and Sajelly confirms the request and recording were discarded.
4. Sajelly presents the customer, products and amounts in a format that is easy to read. The user can tap to hear or replay a short spoken summary.
5. Correcting by speaking:
   - The user can speak a correction.
   - They then review the corrected note and hear its updated summary.
   - Unrelated details stay unchanged.
6. Confirming:
   - The user can accept the reviewed note through the Confirm button.
   - Sajelly does not claim to have saved the note. It says that saving comes later and returns to the opening screen.
   - Saying "confirm" does not approve the note.

## Clarification questions

| Question | Contributor's answer |
| --- | --- |
| Who reads a handwritten notebook? | The user reads it aloud. Sajelly does not read notebook photos in this interaction. |
| How does recording end? | The user pauses, then sends. Pause keeps the recording, and nothing is sent automatically, including at the four-minute limit ([product scope](TASK-014-approve-realization-inputs/product.md#first-slice-decisions)). |
| When is Sajelly's response heard? | Only when the user taps Play / Replay. |
| How does the user correct an error? | By speaking a correction. Typing-based correction is not in this first slice ([product scope](TASK-014-approve-realization-inputs/product.md#product-capability-coverage)). |
| What does Confirm mean for this first interaction? | The user accepts the reviewed note by tapping Confirm. This does not save anything; Sajelly shows the agreed temporary message and returns to the opening screen. |
| What can the user do before restarting a recording? | Sajelly warns that the recording will be lost, and the user confirms or cancels ([product decision](TASK-014-approve-realization-inputs/product.md#product-decision--restart-confirmation)). |
| How much detail does the ledger note show? | The customer's name, the products as spoken, and the total, paid and remaining amounts. Quantities, unit prices and each individual payment are not in this slice. |
| Does the spoken summary include the amounts? | Yes. It reads back the name, the products, and the total, paid and remaining amounts. Tapping Play is the user's request. |
