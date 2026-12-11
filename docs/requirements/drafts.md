# Draft Requirements

These requirements define how Sajelly reviews, corrects, preserves, and confirms customer and sale information, independently of how the information was provided.

## Terminology

- **Draft:** Unconfirmed customer and sale information that users can review and correct. Draft progress is preserved without changing confirmed business records.
- **Confirmation:** An explicit user action that accepts the currently reviewed draft for saving.
- **Confirmed business record:** Customer and sale information successfully saved following confirmation. It represents the authoritative business information.

### DRAFT-001 — Confirm Replacement of Saved Records

**Product:** [ENTRY-007](../product_definition.md#entry-007).

**Requirement**

When a user intends to replace an existing confirmed business record, Sajelly shall:

1. Present the existing saved details and proposed replacement.
2. Allow the user to explicitly choose **Overwrite** or **Cancel**.
3. Treat **Overwrite** as the explicit confirmation action; no additional confirmation is required.
4. Apply the replacement only when the reviewed draft and existing saved record are still current, as defined in [DRAFT-005](#draft-005--confirm-reviewed-draft).
5. Leave the existing record unchanged when the user cancels or does not confirm.

Replacing a customer's details shall preserve their internal identity according to [Customer Requirements](customers.md).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Compare replacement with saved record | **Given** an existing saved record and a proposed replacement<br>**When** the user reviews the replacement<br>**Then** the existing and proposed details are available for comparison. | — |
| Overwrite commits the replacement | **Given** a valid, current replacement proposal<br>**When** the user selects Overwrite<br>**Then** the replacement is committed according to DRAFT-005 without requiring another confirmation. | — |
| Cancel keeps the saved record | **Given** a proposed replacement<br>**When** the user selects Cancel<br>**Then** the confirmed business record remains unchanged. | — |
| No confirmation, no change | **Given** a proposed replacement<br>**When** no confirmation occurs<br>**Then** the confirmed business record remains unchanged. | — |
| Identity kept after replacement | **Given** a confirmed replacement<br>**When** the record is retrieved<br>**Then** the customer's internal identity and associated history are preserved. | — |

### DRAFT-002 — Review Proposed Details

**Product:** [ENTRY-002](../product_definition.md#entry-002).

**Requirement**

Sajelly shall present the current draft for review before confirmation.

The reviewed draft shall include:

- Customer information defined in [Customer Requirements](customers.md).
- Products and financial information defined in [Sales Requirements](sales.md).
- Missing, invalid, or conflicting information requiring attention.

Draft corrections shall follow [DRAFT-003](#draft-003--apply-corrections-to-a-draft).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Complete draft presented | **Given** a draft with complete information<br>**When** the user opens it for review<br>**Then** the customer and sale details are presented. | — |
| Unresolved issues visible | **Given** a draft with unresolved issues<br>**When** it is reviewed<br>**Then** the known information and specific issues are visible. | — |
| Corrected draft presented | **Given** a draft that has been corrected<br>**When** the user reviews it again<br>**Then** the latest corrected information is presented. | — |

### DRAFT-003 — Apply Corrections to a Draft

**Product:** [ENTRY-003](../product_definition.md#entry-003).

**Requirement**

Sajelly shall allow users to correct draft information before confirmation.

- Update only the fields the user intends to change.
- Preserve unrelated information.
- Recalculate dependent financial values according to [Sales Requirements](sales.md).
- Preserve customer identity when correcting identifying information, according to [Customer Requirements](customers.md).
- Preserve the corrected draft for review without applying changes to confirmed business records.

Corrections shall not automatically confirm a draft, as defined in [DRAFT-005](#draft-005--confirm-reviewed-draft).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Payment corrected | **Given** a draft for طارق حسين with total 15,000 EGP and paid 3,000 EGP<br>**When** paid is corrected to 4,000 EGP<br>**Then** remaining becomes 11,000 EGP while customer information, products, and total remain unchanged. | — |
| One field corrected | **Given** a draft with several fields<br>**When** one field is corrected<br>**Then** unrelated fields remain unchanged except dependent calculated values. | — |
| Customer name corrected | **Given** a customer name correction<br>**When** the correction is applied<br>**Then** the customer's internal identity and existing associations are preserved. | — |
| Corrected draft kept for review | **Given** a corrected draft<br>**When** the correction is preserved<br>**Then** it is available for later review without modifying confirmed business records. | — |

### DRAFT-004 — Handle Incomplete or Invalid Drafts

**Product:** [ENTRY-006](../product_definition.md#entry-006).

**Requirement**

Sajelly shall preserve partial drafts when required information is missing, unclear, or invalid.

- Preserve known information and identify unresolved issues.
- Validate customer information according to [Customer Requirements](customers.md).
- Validate financial information according to [Sales Requirements](sales.md).
- Prevent confirmation while blocking issues remain.
- Allow issues to be resolved through corrections defined in [DRAFT-003](#draft-003--apply-corrections-to-a-draft).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Missing required information | **Given** a draft missing required customer or financial information<br>**When** validation runs<br>**Then** the missing information is identified and confirmation is blocked. | — |
| Invalid financial values | **Given** a draft containing invalid financial values<br>**When** validation runs<br>**Then** the relevant issues are reported and confirmation is blocked. | — |
| Partial draft kept | **Given** a partial draft<br>**When** it is preserved<br>**Then** known values remain available without inventing missing values. | — |
| Issue resolved | **Given** a user resolves an issue<br>**When** the draft is validated again<br>**Then** the resolved issue is cleared while any remaining issues stay visible. | — |
| All blocking issues resolved | **Given** a draft with all blocking issues resolved<br>**When** validation succeeds<br>**Then** it becomes eligible for confirmation but is not automatically confirmed. | — |

### DRAFT-005 — Confirm Reviewed Draft

**Product:** [ENTRY-004](../product_definition.md#entry-004), [ENTRY-005](../product_definition.md#entry-005).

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

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Explicit confirmation commits | **Given** a complete, valid, current draft<br>**When** the user explicitly confirms it<br>**Then** its reviewed customer and sale information are committed together and success is returned only after the commit succeeds. | — |
| Spoken save instruction | **Given** a recording containing a spoken instruction to save<br>**When** it is processed<br>**Then** no confirmation occurs and no confirmed business record is created. | — |
| Draft changed by another user | **Given** another user changes a draft after it was reviewed<br>**When** confirmation of the older version is attempted<br>**Then** no commit occurs and the latest draft is presented for review. | — |
| Saved record changed before Overwrite | **Given** an existing saved record changes after a replacement draft was reviewed<br>**When** the user attempts Overwrite<br>**Then** the replacement is rejected and the latest saved details must be reviewed before confirmation. | — |
| Cancel after a conflict | **Given** the latest details have been presented after a conflict<br>**When** the user cancels<br>**Then** no replacement occurs. | — |
| Commit failure | **Given** a failure occurs while committing customer and sale information<br>**When** the operation fails<br>**Then** confirmed business records remain unchanged and the draft remains available for retry. | — |
| Retried confirmation | **Given** confirmation succeeded but its response was lost<br>**When** the same confirmation is retried<br>**Then** the original committed result is returned without creating another customer or sale or applying another replacement. | — |
| Uncertain commit outcome | **Given** the commit outcome cannot be determined<br>**When** Sajelly reports the result<br>**Then** it does not claim success without confirmation of the committed state. | — |

### DRAFT-006 — Resume Unfinished Work

**Product:** [ENTRY-008](../product_definition.md#entry-008).

**Requirement**

Sajelly shall preserve unfinished draft progress across application closures and backend restarts.

- Preserve the latest draft information and unresolved issues.
- Keep associated recordings and correction history available according to [DRAFT-007](#draft-007--preserve-record-history).
- Allow authorized users to find and resume unfinished drafts according to [Access Requirements](access.md).
- Resume the latest state of a draft rather than treating every correction as a separate unfinished entry.
- Remove confirmed drafts from the unfinished entries list.
- Resuming unfinished work shall not automatically confirm it, according to DRAFT-005.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Reopen the application | **Given** an unfinished draft with multiple corrections<br>**When** the application is closed and reopened<br>**Then** the latest draft information and unresolved issues remain available. | — |
| Backend restart | **Given** an unfinished draft<br>**When** the backend restarts<br>**Then** an authorized user can retrieve and resume its latest persisted state. | — |
| One draft across corrections | **Given** multiple corrections to the same draft<br>**When** unfinished entries are listed<br>**Then** they appear as one unfinished draft rather than separate entries. | — |
| Another user resumes | **Given** one authorized user starts a draft<br>**When** another authorized user resumes it<br>**Then** the latest information is available according to [ACCESS-002](../product_definition.md#access-002). | — |
| Confirmed draft leaves the list | **Given** a confirmed draft<br>**When** unfinished entries are listed<br>**Then** that draft no longer appears in the list. | — |
| Resume without confirming | **Given** an unfinished draft is resumed<br>**When** the user continues working<br>**Then** no confirmation occurs automatically. | — |

### DRAFT-007 — Preserve Record History

**Product:** [ENTRY-009](../product_definition.md#entry-009).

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

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Recording and corrections kept | **Given** a draft with an original recording and corrections<br>**When** its history is retrieved<br>**Then** the original recording and correction history remain associated with the draft. | — |
| Correction recording kept | **Given** a correction made through a new recording<br>**When** the correction is preserved<br>**Then** the correction recording remains available with its history. | — |
| History of a confirmed record | **Given** a confirmed business record<br>**When** an authorized user retrieves its history<br>**Then** the source recordings, corrections, and confirmed details remain available. | — |
| History after replacement | **Given** a saved record is replaced<br>**When** its history is reviewed<br>**Then** earlier source recordings and corrections have not been erased. | — |
| History after a restart | **Given** the application or backend restarts<br>**When** an authorized user retrieves a record's history<br>**Then** its previously preserved information remains available. | — |
| No automatic expiry | **Given** an original recording or correction history exists<br>**When** the MVP continues operating<br>**Then** no automatic retention expiration removes that information. | — |