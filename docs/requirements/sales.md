# Sales Requirements

### SALE-001 — Sale Information

**Requirement**

Sajelly keeps each sale's products, total, initial payment (عربون), remaining balance and currency (EGP). A sale contains at least one product and belongs to a customer identified under [Customer Requirements](customers.md).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| 🧾 One product | **Given** a sale contains one product and complete valid financial details<br>**When** Sajelly checks the sale<br>**Then** the sale is available for review. |  |
| 📦 Several products | **Given** a sale contains several products<br>**When** the user saves and retrieves the sale<br>**Then** Sajelly keeps every product associated with that sale and customer. |  |
| ❌ Missing information | **Given** a sale is missing products, the total or the initial payment<br>**When** the user attempts to confirm the sale<br>**Then** Sajelly blocks saving and identifies the missing information. |  |
| 🔍 Retrieve sale | **Given** a sale is confirmed<br>**When** the user retrieves the sale<br>**Then** Sajelly returns its products, financial details and customer association unchanged. |  |

### SALE-002 — Financial Rules

**Requirement**

Sajelly checks each sale against these rules:

- Currency: Egyptian pounds (EGP), in whole pounds.
- Total: greater than zero and at most 100,000 EGP.
- Initial payment (عربون): required, greater than zero and no greater than the total.
- Remaining balance: total minus initial payment, never negative.

**Acceptance criteria**

When checking one constraint, assume the others hold where possible.

| Scenario | Given / When / Then | Verification |
|---|---|---|
| ✅ Valid amounts | **Given** total and initial payment satisfy the rules<br>**When** Sajelly checks the sale<br>**Then** Sajelly accepts the amounts and calculates the remaining balance as total minus payment. |  |
| 💰 Paid in full | **Given** the initial payment equals the total, including at the maximum total<br>**When** Sajelly checks the sale<br>**Then** the amounts are valid and the remaining balance is zero. |  |
| ❌ Zero or negative | **Given** the total or initial payment is zero or negative<br>**When** Sajelly checks the sale<br>**Then** Sajelly rejects the amounts and identifies the invalid amount. |  |
| ❌ Overpayment | **Given** the initial payment exceeds the total<br>**When** Sajelly checks the sale<br>**Then** Sajelly rejects the amounts and reports the overpayment. |  |
| ❌ Above maximum | **Given** the total or another amount exceeds 100,000 EGP<br>**When** Sajelly checks the sale<br>**Then** Sajelly rejects the amounts. |  |
| ❌ Fraction or currency | **Given** an amount contains a fraction of a pound or is stated in another currency<br>**When** Sajelly checks the sale<br>**Then** Sajelly rejects the amount and explains why. |  |
| 🔄 Correct payment | **Given** the total and payment are valid<br>**When** the user corrects the payment to another valid amount<br>**Then** Sajelly recalculates the remaining balance. |  |

### SALE-003 — Financial Consistency

**Requirement**

Sajelly calculates the remaining balance under [SALE-002](#sale-002--financial-rules).

If the user states a different remaining balance, Sajelly reports the difference and asks which amount is correct. It preserves the amounts the user stated without guessing or silently changing them. The calculated remaining balance is authoritative.

Sajelly blocks confirmation until the inconsistency is resolved, following [Draft Requirements](drafts.md).

**Acceptance criteria**

| Scenario | Given / When / Then | Verification |
|---|---|---|
| ⚠️ Conflicting balance | **Given** the user states a remaining balance different from the calculated balance<br>**When** Sajelly checks the amounts<br>**Then** Sajelly reports the stated and calculated balances and asks for clarification. |  |
| ⏳ Unresolved conflict | **Given** the user has not resolved conflicting amounts<br>**When** the user attempts to confirm the sale<br>**Then** Sajelly blocks confirmation and preserves the original stated amounts. |  |
| ✏️ Corrected amount | **Given** a sale contains conflicting amounts<br>**When** the user corrects an amount and Sajelly checks the amounts again<br>**Then** Sajelly recalculates the remaining balance and clears the inconsistency if the amounts agree. |  |
| ✅ Consistent amounts | **Given** total and payment are valid and there is no conflicting stated balance<br>**When** Sajelly calculates the remaining balance<br>**Then** Sajelly does not ask an unnecessary question about the balance. |  |
