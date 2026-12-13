# Customer Requirements

### CUST-001 — Customer Information

**Requirement**

Sajelly keeps each customer's first and last names. Both are required when saving. Middle name and an identifying note, such as a nickname, occupation, location or relationship, are optional.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 👤 Required names | **Given** a customer has a first and last name but no middle name or identifying note<br>**When** Sajelly checks the customer information<br>**Then** the names satisfy the required customer information. |  |
| ❌ Missing name | **Given** a customer's first or last name is missing<br>**When** the user attempts to save the customer<br>**Then** Sajelly blocks saving and identifies the missing name. |  |
| 📝 Optional details | **Given** a customer has a middle name or identifying note<br>**When** the user saves and retrieves the customer<br>**Then** Sajelly returns those details unchanged. |  |

### CUST-002 — Customer Uniqueness

**Requirement**

Within a business, Sajelly identifies a customer by the combination of first name, optional middle name, last name and optional identifying note.

Two customers may share a name, but they must differ in at least one of these details. Sajelly prevents duplicate customers.

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 👥 Same name | **Given** two customers share a name but have different identifying notes<br>**When** the user saves both customers<br>**Then** Sajelly keeps them as distinct customers. |  |
| 🔁 Duplicate | **Given** a customer already exists with the same identifying details<br>**When** the user attempts to create another customer with those details<br>**Then** Sajelly prevents duplicate creation and identifies the existing customer. |  |
| ❓ Different person | **Given** two different people have identical identifying details<br>**When** the user attempts to register the second person<br>**Then** Sajelly asks for another detail to tell them apart. |  |
| ✏️ Conflicting correction | **Given** a correction would give a customer the same identifying details as another customer<br>**When** Sajelly checks the correction<br>**Then** Sajelly blocks the change and asks for clarification. |  |

### CUST-003 — Identify and Resolve Existing Customers

**Product:** [ENTRY-007](../product_definition.md#entry-007).

**Requirement**

When a user searches for a customer, Sajelly shows matching customers and their available identifying details. If several customers match, Sajelly asks which person the user means before associating financial records.

When the details of a new customer match an existing customer, Sajelly asks whether they are the same person or different people.

Sajelly maintains a stable customer identity independent of names and identifying notes. Correcting those details does not change who owns the existing records. Replacing saved information follows [Draft Requirements](drafts.md).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 🔍 Search | **Given** customers share a name but have different identifying details<br>**When** the user searches for that name<br>**Then** Sajelly shows the matching customers and their available distinguishing details. |  |
| ❓ Several matches | **Given** several customers could match the user's description<br>**When** the user has not identified which customer they mean<br>**Then** Sajelly asks for clarification before associating financial records. |  |
| ✅ One customer | **Given** the intended customer is unambiguous<br>**When** the user selects that customer<br>**Then** Sajelly identifies that customer without unnecessary questions. |  |
| 👥 Different customer | **Given** the supplied details match an existing customer<br>**When** the user says they mean another person<br>**Then** Sajelly asks for distinguishing information without merging or overwriting records. |  |
| ✏️ Name correction | **Given** an existing customer has financial records and a valid name correction<br>**When** the user confirms the correction<br>**Then** Sajelly retains the same customer identity and all existing record associations. |  |
| 📝 Replace details | **Given** the intended existing customer is identified<br>**When** the user requests replacement of saved information<br>**Then** Sajelly follows the review and confirmation process in [Draft Requirements](drafts.md). |  |
