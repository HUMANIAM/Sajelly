# Access Requirements

These requirements define access to Sajelly's business information and traceability of user actions for the MVP.

The product capabilities cover [ACCESS-001](../product_definition.md#access-001) (sign in), [ACCESS-002](../product_definition.md#access-002) (choose trusted helpers), and [ACCESS-003](../product_definition.md#access-003) (sign up). The system requirements below describe MVP access through individual keys. Owner-managed permissions and sign-up are planned for later.

### ACCESS-001 — Access Through Unique Keys

**Requirement**

Sajelly shall restrict access to trusted users through unique individual access keys.

- Each authorized user shall receive a unique access key.
- Access keys shall be validated before granting access to protected information or operations.
- Access keys shall be individually revocable.
- Raw access keys shall not be exposed in application responses or activity history.
- User accounts, conventional passwords, and role-based permissions are outside the MVP scope.

**Acceptance Criteria**

- **Given** a valid access key, **when** a user accesses Sajelly, **then** access is granted.
- **Given** a missing or invalid access key, **when** access is attempted, **then** access is denied without exposing business information.
- **Given** a revoked access key, **when** it is used, **then** access is denied.
- **Given** one user's key is revoked, **when** another user accesses Sajelly with a valid key, **then** their access remains unaffected.
- **Given** two trusted users, **when** their access keys are issued, **then** each key uniquely identifies its assigned user.

### ACCESS-002 — Shared Business Information

**Requirement**

All authorized users shall share access to the same business information, including:

- Saved customers and financial records.
- Unfinished drafts and unresolved issues.
- Original and correction recordings.
- Correction history.

Authorized users may create, review, correct, confirm, and resume drafts, including drafts started by other authorized users.

Draft modification and confirmation shall follow [Draft Requirements](drafts.md).

**Acceptance Criteria**

- **Given** an authorized user creates a draft, **when** another authorized user accesses the unfinished drafts, **then** the same draft is available.
- **Given** an authorized user resumes another user's draft, **when** they open it, **then** its latest details, recordings, corrections, and unresolved issues are available.
- **Given** an authorized user confirms a customer record, **when** another authorized user retrieves that customer, **then** the confirmed information is accessible.
- **Given** two authorized users access the same draft, **when** either modifies or confirms it, **then** the concurrency and confirmation rules defined in [Draft Requirements](drafts.md) apply.
- **Given** a user without a valid access key, **when** they request shared business information, **then** access is denied.

### ACCESS-003 — Traceability

**Product:** [ENTRY-009](../product_definition.md#entry-009) (revisit a saved entry).

**Requirement**

Sajelly shall associate changes and confirmations with the identity of the authorized user whose access key was used.

- Each recorded change and confirmation shall be attributable to the user who performed it.
- Attribution shall not require storing the raw access key in the activity history.
- Attribution information shall remain available with the associated record history.
- History retention shall follow [Draft Requirements](drafts.md).

**Acceptance Criteria**

- **Given** an authorized user corrects a draft, **when** the correction is recorded, **then** the history identifies the user who performed it.
- **Given** another authorized user confirms that draft, **when** confirmation succeeds, **then** the confirmation is attributed to that second user.
- **Given** multiple users modify the same draft, **when** its history is retrieved, **then** individual actions remain distinguishable by user.
- **Given** an application or backend restart, **when** the history is retrieved, **then** user attribution remains available.
- **Given** an access key is revoked, **when** earlier history is retrieved by an authorized user, **then** existing attribution remains intact.