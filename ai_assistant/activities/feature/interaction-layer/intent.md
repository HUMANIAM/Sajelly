# Sajelly — Voice Interaction for Ledger Review

**Author:** Sajelly contributor (name to confirm)  
**Category:** `feature`  
**Date:** 2026-11-25

## Intent

Sajelly enables a workshop user to dictate customer orders and payments in natural Egyptian Arabic, including entries read aloud from a handwritten notebook. It organizes what was said into a clear ledger note that the user can read or hear, correct if needed, and explicitly confirm.

The experience should be simple enough to use with a small number of controls, without requiring the user to manage a conversation or learn a complicated interface.

## Scope

**In:**
- A minimal opening screen showing the complete **سجّلي** name, one prominent microphone button, and **اضغط عشان تبدأ التسجيل**. No note editing or confirmation actions appear before a note exists.
- The user taps the main button to begin speaking and taps it again to **Send** the recording.
- Sajelly shows that it is processing the recording while the user waits.
- The response presents the customer details as a readable ledger note: names, products, dimensions, quantities, unit prices, and each individual payment in its original order. Sajelly does not invent missing information or announce totals unless requested.
- The same main button becomes **Play / Replay** once the response is ready. The user chooses when to hear it.
- After hearing the response, the user can select **Correct** to speak another correction, or manually edit the proposed note. Only the intended details change.
- The user can **Confirm** the reviewed note by tapping the confirmation button. For this first interaction, confirmation means the note is correct, not that it has been saved.

**Out:**
- Reading handwriting directly from images or photos; the person reads the notebook aloud.
- Saving records to a database, retrieving past records, account management, and unfinished-draft recovery.
- Automatic sending, automatic playback, changing controls by voice, or confirming by spoken command.

## Completion conditions

1. On opening Sajelly, the user sees only the complete **سجّلي** name, a microphone button, and **اضغط عشان تبدأ التسجيل**.
2. The user can tap once to record an entry in Egyptian Arabic and tap the same button again to send it.
3. While waiting, the user can tell that Sajelly is working and does not mistake the wait for a completed response.
4. Sajelly presents the customer order and individual payments in a format that is easy to read. The user can tap the main button to hear or replay the response.
5. After hearing the response, the user can speak a correction or manually edit an existing note, review the corrected result, and keep unrelated details unchanged.
6. The user can accept the reviewed note through the Confirm button. Sajelly does not claim to have saved the note, and saying "confirm" does not approve it.

## Clarification questions

| Question | Contributor's answer |
| --- | --- |
| Who reads a handwritten notebook? | The user reads it aloud. Sajelly does not read notebook photos in this interaction. |
| How does recording end? | The user taps the same main button to send. It does not send automatically after silence. |
| When is Sajelly's response heard? | The main button becomes Play / Replay when the response is ready. Playback starts only when tapped. |
| How does the user correct an error? | After playback, Correct starts another spoken recording. Manual editing is also available once a note exists. |
| What does Confirm mean for this first interaction? | The user accepts the reviewed note by tapping Confirm. This does not save anything to the database. |

## Review

**Status:** Awaiting contributor review  
**Contributor decision:** Pending
