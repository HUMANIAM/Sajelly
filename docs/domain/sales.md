# Sales — Business domain

Sajelly serves small businesses that record customer purchases, payments and outstanding balances. This document explains the concepts and their relationships, independently of how the software captures or stores them.

## Concepts

| Concept | Meaning |
|---|---|
| Customer | The person buying products from the business. One customer can have several sales. |
| Sale | A customer's purchase of one or more products for an agreed total amount. |
| Product | An item sold by the business, for example an oven or grill. |
| Total | The agreed amount the customer owes for the sale before payments are deducted. |
| Initial payment (عربون) | The amount paid when the sale is agreed. |
| Remaining balance (باقي) | The unpaid amount of the sale: total minus the amount paid. |
| Currency | The monetary unit in which an amount is expressed. |
| Ledger | The business's record of confirmed financial information. An unfinished draft is not a confirmed sale. |

## Example

A customer buys an oven for 15,000 EGP and makes an initial payment of 3,000 EGP. The sale's remaining balance is 12,000 EGP. The customer and the sale are distinct concepts: identifying the customer does not identify a particular purchase.

## Capabilities

![Sales capabilities: an individual sale (create, read, update, delete, speak), past sales (search, filter, list) and business insights (aggregate, compare, rank, trends)](sales.png)

The [product definition](../product_definition.md) and [requirements](../requirements/sales.md) decide which of these Sajelly delivers.

## Related project knowledge

- [Product definition](../product_definition.md) — the capabilities and experience Sajelly provides.
- [Sales requirements](../requirements/sales.md) — the precise financial rules and acceptance conditions.
- [Customer requirements](../requirements/customers.md) — customer identification and uniqueness.
- [Draft requirements](../requirements/drafts.md) — review and confirmation of unfinished business information.

Use these concepts consistently in requirements, architecture, design and code. The requirements own Sajelly's specific constraints; this document does not introduce new product behavior.
