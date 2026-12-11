# Privacy Requirements

### PRIVACY-001 — Accept the user agreement

**Product:** [Privacy and user agreement](../product_definition.md#privacy-and-user-agreement).

Before real-data use, present the current agreement and privacy notice in readable and playable form. Require explicit acceptance and retain the accepted version and time for the user. Enforce the gate on processing, not just the screen. Allow a deployment configuration to disable the gate only in isolated synthetic-data development/test mode; default enabled. The Product Engineer must approve final notice and agreement before real-data release.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| First use | **Given** no current agreement accepted<br>**When** Sajelly opens<br>**Then** the user can read or hear the terms and provider disclosure; recording and processing are blocked until explicit acceptance. | — |
| Accepted | **Given** the user accepts the current agreement<br>**When** proceeding<br>**Then** the version and time are recorded and use is allowed subject to other access and release gates. | — |
| Declined or direct request | **Given** acceptance is absent or declined<br>**When** recording or processing is attempted, including through a direct API request<br>**Then** no real customer data is processed or sent to the provider. | — |
| Changed agreement | **Given** a materially revised agreement<br>**When** the user returns<br>**Then** current terms must be accepted before real-data use. | — |
| Synthetic test mode | **Given** an isolated synthetic-data test configuration with gate disabled<br>**When** the test opens Sajelly<br>**Then** the agreement screen is skipped. | — |
| Real-data configuration | **Given** a real-data deployment configured with the agreement gate disabled<br>**When** the system starts or processing is attempted<br>**Then** the unsafe configuration is rejected and real-data processing remains blocked. | — |

### PRIVACY-002 — External processing

Only transmit information necessary for the requested Speech Model operation to the approved provider. Do not send real customer information before PRIVACY-001 and the release compliance checks are satisfied. Disclose the actual provider and processing conditions; protect information in transit, at rest and in logs.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| Provider disclosure | **Given** the OpenAI API is configured<br>**When** the agreement and privacy notice are presented<br>**Then** they identify OpenAI and accurately describe the speech data shared, purpose, retention and relevant transfers. | — |
| Minimal request | **Given** a speech request with unrelated ledger data available<br>**When** invoking the provider<br>**Then** only necessary recording, current context or supplied text is sent; unrelated ledger records are excluded. | — |
| No approved release | **Given** applicable legal basis, provider terms or transfer safeguards have not been verified<br>**When** real-data use is attempted<br>**Then** real-data processing is not enabled. | — |

The exact configuration name, acceptance storage, controls and approved legal text are design/release work, not implemented here.
