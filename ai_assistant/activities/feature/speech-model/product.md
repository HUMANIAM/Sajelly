# Speech Model — Product Handover

## Contribution

The [approved intent](intent.md) is supported by Sajelly's existing product definition. The original Speech Model scope is unchanged. On 2026-12-11 Ibrahim additionally requested an accessible user agreement, disclosure of the current external provider (OpenAI), applicable privacy obligations and a configurable test-only agreement bypass. The [product privacy section](../../../../docs/product_definition.md#privacy-and-user-agreement) owns that decision. The agreement must be in place before real customer data is processed; synthetic-data tests can exercise the speech slice independently.

## Engineering artifacts

[Sajelly Speech Entry](../../../../docs/product_definition.md#speech-entry):
- [SPEECH-001](../../../../docs/product_definition.md#speech-001--describe-one-customer) — understand spoken customer and purchase information.
- [SPEECH-002](../../../../docs/product_definition.md#speech-002--review-customer-details) — let the user hear what Sajelly understood.
- [SPEECH-003](../../../../docs/product_definition.md#speech-003--correct-by-voice-or-typing) — understand spoken corrections in context.

## Handover to System Analyst

The agreed slice covers understanding initial speech and corrections using the supplied context, and speaking supplied text on request. The Speech Model does not own financial validation, confirmation or persistence. Existing first-slice exclusions remain in effect.

## PR

[#135](https://github.com/HUMANIAM/WebAcademy/pull/135)
