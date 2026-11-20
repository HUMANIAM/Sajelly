# Sales Requirements

These requirements define sale information, financial rules, and consistency independently of how the information is provided.

### SALE-001 — Sale Information

**Requirement**

Sajelly shall maintain the following information for a sale:

- One or more products.
- Total amount.
- Initial payment (عربون).
- Remaining balance.
- Currency (EGP).

Each sale shall be associated with a customer identified according to [Customer Requirements](customers.md).

**Acceptance Criteria**

- **Given** a sale with one product and complete financial details, **when** the sale is validated, **then** its information is available for review.
- **Given** a sale with multiple products, **when** the sale is saved and retrieved, **then** all products remain associated with the same sale and customer.
- **Given** a sale missing products, total, or initial payment, **when** confirmation is attempted, **then** saving is blocked and the missing information is identified.
- **Given** a confirmed sale, **when** it is retrieved, **then** its products, financial details, and customer association are preserved.

### SALE-002 — Financial Rules

**Requirement**

Sajelly shall enforce the following financial rules:

- Currency shall be Egyptian pounds (EGP).
- Amounts shall be whole pounds without fractional values.
- Total shall be greater than zero and no greater than 100,000 EGP.
- Initial payment (عربون) shall be mandatory and greater than zero.
- Initial payment shall not exceed the total.
- Remaining balance shall be calculated as `total - paid`.
- Remaining balance shall not be negative.

**Acceptance Criteria**

- **Given** total 15,000 EGP and paid 3,000 EGP, **when** the amounts are validated, **then** remaining is 12,000 EGP.
- **Given** total 100,000 EGP and paid 100,000 EGP, **when** validated, **then** the amounts are valid and remaining is zero.
- **Given** total or paid equal to zero or a negative amount, **when** validated, **then** validation fails with the relevant field issue.
- **Given** paid greater than total, **when** validated, **then** validation fails and overpayment is reported.
- **Given** an amount exceeding 100,000 EGP, **when** validated, **then** validation fails.
- **Given** a fractional amount or currency other than EGP, **when** validated, **then** validation fails with an explanation of the unsupported value.
- **Given** valid total and paid amounts, **when** paid changes, **then** remaining is recalculated accordingly.

### SALE-003 — Financial Consistency

**Requirement**

Sajelly shall detect inconsistencies between user-provided financial information and the calculated remaining balance.

- The calculated remaining balance shall be authoritative.
- Sajelly shall report inconsistent financial information and request clarification.
- Sajelly shall not guess or silently modify user-provided financial amounts.
- Unresolved financial inconsistencies shall prevent confirmation, according to [Draft Requirements](drafts.md).

**Acceptance Criteria**

- **Given** total 15,000 EGP, paid 3,000 EGP, and a stated remaining of 13,000 EGP, **when** validated, **then** Sajelly calculates 12,000 EGP and reports the inconsistency.
- **Given** inconsistent financial information, **when** the user has not clarified it, **then** the original provided values remain available and confirmation is blocked.
- **Given** the user corrects an inconsistent amount, **when** validation runs again, **then** remaining is recalculated and the inconsistency is resolved if the values now agree.
- **Given** total and paid are valid and no conflicting remaining amount was provided, **when** remaining is calculated, **then** no unnecessary clarification is requested.