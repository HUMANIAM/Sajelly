# Draft Requirements

These requirements define how Sajelly reviews, corrects, preserves, and confirms customer and sale information, independently of how the information was provided.

## Terminology

- **Draft:** Unconfirmed customer and sale information that users can review and correct. Draft progress is preserved without changing confirmed business records.
- **Confirmation:** An explicit user action that accepts the currently reviewed draft for saving.
- **Confirmed business record:** Customer and sale information successfully saved following confirmation. It represents the authoritative business information.

### DRAFT-001 — Confirm Replacement of Saved Records

**Requirement**

When a user intends to replace an existing confirmed business record, Sajelly shall:

1. Present the existing saved details and proposed replacement.
2. Allow the user to explicitly choose **Overwrite** or **Cancel**.
3. Treat **Overwrite** as the explicit confirmation action; no additional confirmation is required.
4. Apply the replacement only when the reviewed draft and existing saved record are still current, as defined in [DRAFT-005](#draft-005--confirm-reviewed-draft).
5. Leave the existing record unchanged when the user cancels or does not confirm.

Replacing a customer's details shall preserve their internal identity according to [Customer Requirements](customers.md).

**Acceptance Criteria**

- **Given** an existing saved record and a proposed replacement, **when** the user reviews the replacement, **then** the existing and proposed details are available for comparison.
- **Given** a valid, current replacement proposal, **when** the user selects Overwrite, **then** the replacement is committed according to DRAFT-005 without requiring another confirmation.
- **Given** a proposed replacement, **when** the user selects Cancel, **then** the confirmed business record remains unchanged.
- **Given** a proposed replacement, **when** no confirmation occurs, **then** the confirmed business record remains unchanged.
- **Given** a confirmed replacement, **when** the record is retrieved, **then** the customer's internal identity and associated history are preserved.

### DRAFT-002 — Review Proposed Details

**Requirement**

Sajelly shall present the current draft for review before confirmation.

The reviewed draft shall include:

- Customer information defined in [Customer Requirements](customers.md).
- Products and financial information defined in [Sales Requirements](sales.md).
- Missing, invalid, or conflicting information requiring attention.

Draft corrections shall follow [DRAFT-003](#draft-003--apply-corrections-to-a-draft).

**Acceptance Criteria**

- **Given** a draft with complete information, **when** the user opens it for review, **then** the customer and sale details are presented.
- **Given** a draft with unresolved issues, **when** it is reviewed, **then** the known information and specific issues are visible.
- **Given** a draft that has been corrected, **when** the user reviews it again, **then** the latest corrected information is presented.

### DRAFT-003 — Apply Corrections to a Draft

**Requirement**

Sajelly shall allow users to correct draft information before confirmation.

- Update only the fields the user intends to change.
- Preserve unrelated information.
- Recalculate dependent financial values according to [Sales Requirements](sales.md).
- Preserve customer identity when correcting identifying information, according to [Customer Requirements](customers.md).
- Preserve the corrected draft for review without applying changes to confirmed business records.

Corrections shall not automatically confirm a draft, as defined in [DRAFT-005](#draft-005--confirm-reviewed-draft).

**Acceptance Criteria**

- **Given** a draft for طارق حسين with total 15,000 EGP and paid 3,000 EGP, **when** paid is corrected to 4,000 EGP, **then** remaining becomes 11,000 EGP while customer information, products, and total remain unchanged.
- **Given** a draft with several fields, **when** one field is corrected, **then** unrelated fields remain unchanged except dependent calculated values.
- **Given** a customer name correction, **when** the correction is applied, **then** the customer's internal identity and existing associations are preserved.
- **Given** a corrected draft, **when** the correction is preserved, **then** it is available for later review without modifying confirmed business records.

### DRAFT-004 — Handle Incomplete or Invalid Drafts

**Requirement**

Sajelly shall preserve partial drafts when required information is missing, unclear, or invalid.

- Preserve known information and identify unresolved issues.
- Validate customer information according to [Customer Requirements](customers.md).
- Validate financial information according to [Sales Requirements](sales.md).
- Prevent confirmation while blocking issues remain.
- Allow issues to be resolved through corrections defined in [DRAFT-003](#draft-003--apply-corrections-to-a-draft).

**Acceptance Criteria**

- **Given** a draft missing required customer or financial information, **when** validation runs, **then** the missing information is identified and confirmation is blocked.
- **Given** a draft containing invalid financial values, **when** validation runs, **then** the relevant issues are reported and confirmation is blocked.
- **Given** a partial draft, **when** it is preserved, **then** known values remain available without inventing missing values.
- **Given** a user resolves an issue, **when** the draft is validated again, **then** the resolved issue is cleared while any remaining issues stay visible.
- **Given** a draft with all blocking issues resolved, **when** validation succeeds, **then** it becomes eligible for confirmation but is not automatically confirmed.

### DRAFT-005 — Confirm Reviewed Draft

**Requirement**

Sajelly shall commit customer and sale information to confirmed business records only after explicit confirmation of the current reviewed draft.

- For a new entry, Speech Entry shall provide a green confirmation button.
- For replacement, the explicit Overwrite action defined in DRAFT-001 serves as confirmation.
- Voice instructions, processing, corrections, issue resolution, and draft resumption shall never automatically confirm a draft.
- Confirmation shall commit the customer and sale information included in the reviewed draft together.
- A failed commit shall leave confirmed business records unchanged and preserve the draft for recovery or retry.
- Report success only after the commit has been confirmed successful.
- Retrying the same successful confirmation shall not create duplicate business changes.

**Concurrent changes**

Multiple authorized users may access the same draft or confirmed record from different sessions, devices, or tabs.

Before committing, Sajelly shall verify that:

1. The draft has not changed since the user reviewed it.
2. For replacement, the existing confirmed record has not changed since its saved details were presented for review.

If either has changed, Sajelly shall reject the stale confirmation without modifying confirmed business records, present the latest relevant details, and require renewed review and confirmation.

These checks shall apply again to every subsequent confirmation attempt.

**Acceptance Criteria**

- **Given** a complete, valid, current draft, **when** the user explicitly confirms it, **then** its reviewed customer and sale information are committed together and success is returned only after the commit succeeds.
- **Given** a recording containing a spoken instruction to save, **when** it is processed, **then** no confirmation occurs and no confirmed business record is created.
- **Given** another user changes a draft after it was reviewed, **when** confirmation of the older version is attempted, **then** no commit occurs and the latest draft is presented for review.
- **Given** an existing saved record changes after a replacement draft was reviewed, **when** the user attempts Overwrite, **then** the replacement is rejected and the latest saved details must be reviewed before confirmation.
- **Given** the latest details have been presented after a conflict, **when** the user cancels, **then** no replacement occurs.
- **Given** a failure occurs while committing customer and sale information, **when** the operation fails, **then** confirmed business records remain unchanged and the draft remains available for retry.
- **Given** confirmation succeeded but its response was lost, **when** the same confirmation is retried, **then** the original committed result is returned without creating another customer or sale or applying another replacement.
- **Given** the commit outcome cannot be determined, **when** Sajelly reports the result, **then** it does not claim success without confirmation of the committed state.

### DRAFT-006 — Resume Unfinished Work

**Requirement**

Sajelly shall preserve unfinished draft progress across application closures and backend restarts.

- Preserve the latest draft information and unresolved issues.
- Keep associated recordings and correction history available according to [DRAFT-007](#draft-007--preserve-record-history).
- Allow authorized users to find and resume unfinished drafts according to [Access Requirements](access.md).
- Resume the latest state of a draft rather than treating every correction as a separate unfinished entry.
- Remove confirmed drafts from the unfinished entries list.
- Resuming unfinished work shall not automatically confirm it, according to DRAFT-005.

**Acceptance Criteria**

- **Given** an unfinished draft with multiple corrections, **when** the application is closed and reopened, **then** the latest draft information and unresolved issues remain available.
- **Given** an unfinished draft, **when** the backend restarts, **then** an authorized user can retrieve and resume its latest persisted state.
- **Given** multiple corrections to the same draft, **when** unfinished entries are listed, **then** they appear as one unfinished draft rather than separate entries.
- **Given** one authorized user starts a draft, **when** another authorized user resumes it, **then** the latest information is available according to ACCESS-002.
- **Given** a confirmed draft, **when** unfinished entries are listed, **then** that draft no longer appears in the list.
- **Given** an unfinished draft is resumed, **when** the user continues working, **then** no confirmation occurs automatically.

### DRAFT-007 — Preserve Record History

**Requirement**

Sajelly shall preserve source information and correction history for unfinished drafts and confirmed business records.

- Preserve original recordings, correction recordings, and correction history.
- Preserve the relationship between the source information, subsequent corrections, and the confirmed business record.
- Retain the final confirmed details as the authoritative business record.
- Preserve original recordings and correction history when information is corrected or a saved record is replaced.
- Keep associated recordings and history accessible after confirmation and across application and backend restarts.
- Retain recordings and correction history indefinitely for the MVP, without automatic expiration.

Access to history and attribution of changes shall follow [Access Requirements](access.md).

**Acceptance Criteria**

- **Given** a draft with an original recording and corrections, **when** its history is retrieved, **then** the original recording and correction history remain associated with the draft.
- **Given** a correction made through a new recording, **when** the correction is preserved, **then** the correction recording remains available with its history.
- **Given** a confirmed business record, **when** an authorized user retrieves its history, **then** the source recordings, corrections, and confirmed details remain available.
- **Given** a saved record is replaced, **when** its history is reviewed, **then** earlier source recordings and corrections have not been erased.
- **Given** the application or backend restarts, **when** an authorized user retrieves a record's history, **then** its previously preserved information remains available.
- **Given** an original recording or correction history exists, **when** the MVP continues operating, **then** no automatic retention expiration removes that information.