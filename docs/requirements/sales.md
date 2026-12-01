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

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| One product, complete details | **Given** a sale with one product and complete financial details<br>**When** the sale is validated<br>**Then** its information is available for review. | — |
| Several products | **Given** a sale with multiple products<br>**When** the sale is saved and retrieved<br>**Then** all products remain associated with the same sale and customer. | — |
| Missing products or amounts | **Given** a sale missing products, total, or initial payment<br>**When** confirmation is attempted<br>**Then** saving is blocked and the missing information is identified. | — |
| Confirmed sale retrieved | **Given** a confirmed sale<br>**When** it is retrieved<br>**Then** its products, financial details, and customer association are preserved. | — |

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

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Remaining is total minus paid | **Given** total 15,000 EGP and paid 3,000 EGP<br>**When** the amounts are validated<br>**Then** remaining is 12,000 EGP. | — |
| Paid in full | **Given** total 100,000 EGP and paid 100,000 EGP<br>**When** validated<br>**Then** the amounts are valid and remaining is zero. | — |
| Zero or negative amount | **Given** total or paid equal to zero or a negative amount<br>**When** validated<br>**Then** validation fails with the relevant field issue. | — |
| Overpayment | **Given** paid greater than total<br>**When** validated<br>**Then** validation fails and overpayment is reported. | — |
| Above 100,000 EGP | **Given** an amount exceeding 100,000 EGP<br>**When** validated<br>**Then** validation fails. | — |
| Fraction or other currency | **Given** a fractional amount or currency other than EGP<br>**When** validated<br>**Then** validation fails with an explanation of the unsupported value. | — |
| Remaining follows paid | **Given** valid total and paid amounts<br>**When** paid changes<br>**Then** remaining is recalculated accordingly. | — |

### SALE-003 — Financial Consistency

**Requirement**

Sajelly shall detect inconsistencies between user-provided financial information and the calculated remaining balance.

- The calculated remaining balance shall be authoritative.
- Sajelly shall report inconsistent financial information and request clarification.
- Sajelly shall not guess or silently modify user-provided financial amounts.
- Unresolved financial inconsistencies shall prevent confirmation, according to [Draft Requirements](drafts.md).

**Acceptance Criteria**

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Stated remaining conflicts | **Given** total 15,000 EGP, paid 3,000 EGP, and a stated remaining of 13,000 EGP<br>**When** validated<br>**Then** Sajelly calculates 12,000 EGP and reports the inconsistency. | — |
| Unclarified inconsistency | **Given** inconsistent financial information<br>**When** the user has not clarified it<br>**Then** the original provided values remain available and confirmation is blocked. | — |
| Inconsistency corrected | **Given** the user corrects an inconsistent amount<br>**When** validation runs again<br>**Then** remaining is recalculated and the inconsistency is resolved if the values now agree. | — |
| Consistent amounts | **Given** total and paid are valid and no conflicting remaining amount was provided<br>**When** remaining is calculated<br>**Then** no unnecessary clarification is requested. | — |