# Customer Requirements

These requirements define customer information, uniqueness, and identification across Sajelly, independently of how customer information is provided.

### CUST-001 — Customer Information

**Requirement**

Sajelly shall maintain the following customer information:

- First name — mandatory.
- Last name — mandatory.
- Middle name — optional.
- Identifying note — optional, such as occupation, location, nickname, or relationship.

**Acceptance Criteria**

- **Given** a customer with first and last names, **when** middle name and identifying note are absent, **then** the customer information is valid.
- **Given** a customer missing either first or last name, **when** saving is attempted, **then** saving is blocked and the missing information is identified.
- **Given** a customer with a middle name or identifying note, **when** the customer is saved and retrieved, **then** those details are preserved.

### CUST-002 — Customer Uniqueness

**Requirement**

The combination of first name, optional middle name, last name, and optional identifying note shall uniquely identify a customer within the business.

Sajelly shall not create two customers with identical identifying information.

Customers may share the same name when their complete identifying information differs.

**Acceptance Criteria**

- **Given** two customers with identical names but different identifying notes, **when** both are saved, **then** they have distinct customer identities.
- **Given** an existing customer, **when** creating another customer with identical identifying information, **then** Sajelly prevents duplicate creation and identifies the existing customer.
- **Given** two distinct people with identical identifying information, **when** the user attempts to register the second person, **then** Sajelly requests additional distinguishing information.
- **Given** a correction to customer information that would duplicate another customer's identifying combination, **when** the correction is validated, **then** the conflicting change is blocked and clarification is requested.

### CUST-003 — Identify and Resolve Existing Customers

**Product:** [ENTRY-007](../product_definition.md#entry-007).

**Requirement**

Sajelly shall help users identify the intended customer when searching, selecting, or confirming customer information.

- Present matching customers with their available identifying information, including the identifying note.
- Ask for clarification when multiple customers could match the user's intent.
- When a new customer's identifying information matches an existing customer, ask whether the user means the existing customer or a different person.
- Never associate financial records with an ambiguously identified customer.
- Use a stable internal `customer_id` for customer and financial record associations, independent of changes to customer names or identifying notes.
- Preserve the customer's internal identity and existing record associations when correcting their identifying information.

Replacing an existing customer's saved information shall follow the confirmation requirements in [Draft Requirements](drafts.md).

**Acceptance Criteria**

- **Given** multiple customers with the same name but different identifying information, **when** the user searches for that name, **then** Sajelly presents the matching customers with their available distinguishing details.
- **Given** multiple possible matches, **when** the user has not identified the intended customer, **then** Sajelly requests clarification before associating financial information.
- **Given** a single unambiguously identified customer, **when** the user selects that customer, **then** Sajelly resolves their internal identity without unnecessary clarification.
- **Given** an existing customer with matching identifying information, **when** the user intends to register a different person, **then** Sajelly asks for additional distinguishing information rather than merging or overwriting the existing record.
- **Given** a customer whose name is corrected, **when** the valid correction is applied, **then** their `customer_id` and existing financial associations remain unchanged.
- **Given** an identified existing customer, **when** the user requests replacement of saved information, **then** Sajelly follows the explicit review and confirmation process defined in [Draft Requirements](drafts.md).