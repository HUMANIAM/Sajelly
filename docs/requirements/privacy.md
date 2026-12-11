# Privacy Requirements

### PRIVACY-001 — Accept the user agreement

**Product:** [Privacy and User Agreement](../product_definition.md#privacy-and-user-agreement).

**Requirement**

Identify the user through [ACCESS-001](access.md#access-001--access-through-unique-keys). Present the current agreement in readable and playable form before use. Record explicit acceptance, its version and time for that user. Deny protected operations without current acceptance.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| First use | **Given** an identified user without current acceptance<br>**When** Sajelly opens<br>**Then** they can read or hear the agreement and cannot proceed without accepting. | — |
| Accepted | **Given** the agreement is presented<br>**When** the user accepts<br>**Then** acceptance, version and time are recorded for that user, and use is allowed. | — |
| Declined or direct request | **Given** the user has not accepted or has declined<br>**When** they attempt a protected operation, including a direct API request<br>**Then** the operation is denied without processing customer data. | — |
| Different user or agreement | **Given** another user's acceptance or an outdated accepted version<br>**When** the user returns or attempts a protected operation<br>**Then** they must accept the current agreement before proceeding. | — |

### PRIVACY-002 — External processing

**Product:** [Privacy and User Agreement](../product_definition.md#privacy-and-user-agreement).

**Requirement**

Disclose the actual external provider and its processing conditions. Send only the information necessary for the requested operation to the approved provider.

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Provider disclosure | **Given** a configured external provider<br>**When** the agreement and privacy notice are presented<br>**Then** they identify the provider, data shared, purpose, retention and relevant transfers. | — |
| Minimal request | **Given** a speech request with unrelated ledger data available<br>**When** invoking the provider<br>**Then** only necessary recording, context or supplied text is sent. | — |
