# Privacy Requirements

### PRIVACY-001 — Accept the user agreement

**Product:** [Privacy and user agreement](../product_definition.md#privacy-and-user-agreement).

Present the current agreement in readable and playable form before use. Require explicit acceptance; record its version and time. Block use and direct processing requests without acceptance. A deployment configuration may skip the gate only in isolated synthetic-data tests; default enabled.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| First use | **Given** no current agreement accepted<br>**When** Sajelly opens<br>**Then** the user can read or hear the terms and provider disclosure; recording and processing are blocked until explicit acceptance. | — |
| Accepted | **Given** the user accepts the current agreement<br>**When** proceeding<br>**Then** the version and time are recorded and use is allowed subject to other access and release gates. | — |
| Declined or direct request | **Given** acceptance is absent or declined<br>**When** recording or processing is attempted, including through a direct API request<br>**Then** use is blocked and no customer data is processed or sent to the provider. | — |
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

**Handover:** Verify applicable legal obligations, lawful basis, notices and transfers before real-data release. For the current OpenAI API integration, check [data controls](https://developers.openai.com/api/docs/guides/your-data) and [DPA](https://openai.com/policies/data-processing-addendum/), including actual account settings and retention. Agreement acceptance alone does not establish compliance. Configuration and final agreement content belong to design and release.
