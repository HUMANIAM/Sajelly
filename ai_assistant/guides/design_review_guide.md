# Low-level design and review

This guide covers low-level design: the responsibilities, data, interfaces,
classes, and interactions inside the proposed solution. The design owner uses
it to prepare and self-review the design; the design reviewer uses it to check
that the design can satisfy its requirements.

Carry reusable lessons forward by updating these rules directly.
Keep this guide independent of feature-specific artifacts.

## Structure the design document

Start with one document that introduces the design and links to any detailed
sections. Use the following order where it fits the work; a small change may
need only a few paragraphs.

1. **Goal and scope.** Explain what the design addresses and link the relevant requirements. State the boundaries of the change.
2. **Solution overview.** Name the main parts, explain what each does, and show how they work together. Use a simple diagram when it helps.
3. **Design details.** Group details by responsibility. Describe the data, interfaces, rules, classes, and relationships needed to understand each part.
4. **Important flows.** Explain the main path and relevant failures, retries, or conflicting updates. Use a sequence diagram when it makes the interaction clearer.
5. **Verification.** Explain how the design will be checked against its requirements. Distinguish planned checks from results already obtained.

Describe each class fully in one section or diagram. Other diagrams can refer
to that section instead of repeating the full definition. Keep long explanations
in the surrounding text.

Split large diagrams into smaller diagrams for individual parts or flows.
Preserve all classes, fields, methods, connections, arrow directions,
relationship counts, and rules when doing so. Call out intentional design changes.

## Link the supporting files

- Link the requirements the design addresses instead of copying them into the design document.
- Link classes and interfaces to their actual Sajelly definitions when they exist. Mark proposed code locations clearly; do not link to files that do not exist.
- If the code only declares data types or interfaces, say that the behavior is still unimplemented. These declarations do not prove that the application works.
- Keep each editable diagram file beside its exported image and link both. Regenerate the image whenever the diagram changes.
- Link existing tests and their results when available. Label future checks as planned; naming a test does not mean it has passed.

## Check what the reviewer sees

1. Open the exported image on its own and in the intended document at normal reading width. Use about 850 pixels when no narrower target is specified; check light and dark surroundings where supported.
2. Read class names, members, labels, cardinalities, and arrow directions without zoom. Check for clipping, overlapping text, and invisible lines; split dense views further.
3. Give static images an opaque, contrasting background. Verify the exported SVG paints that background and text fits its boxes with the actual font and labels.
4. Compare the image with its source and verify ownership, design preservation, and navigation. A reviewer other than the author examines the exported result as well as the source diff.
5. Record the revision, rendering tool/version, viewing conditions, result, and limitations in the feature's existing validation evidence. Presentation checks do not prove application behavior.

## Owner and reviewer responsibilities

- **Design owner:** Structure the design using the sections above, link its supporting files, and complete the self-review checks before requesting review. Walk each flow through the text, the contracts and every diagram, and check that they agree on the order of steps and on when state changes. Correct findings or explain the decision clearly.
- **Review layer by layer.** Review the design one layer at a time, from the data model and its interfaces through storage and the transport schema to the service and the routes. Close each layer before the next, and keep the review's progress in one PR comment.
- **Design reviewer:** Follow the design from requirements through responsibilities, interfaces, and flows. Challenge unclear ownership, missing rules, failure handling, and unsupported verification claims. Check every code contract against [documenting code as a contract](documentation.md#document-code-as-a-contract) and the [Designer's working principles](../roles/design.md#2-working-principles). Ask: does every name come from the product definition? Does each interface offer only what its consumer needs? Does the service only orchestrate? Does the data enforce the invariants? Does every failure say what went wrong and how to recover, and blame the right party? Inspect the exported diagrams using the same self-review checks and point findings to the relevant design section or source definition.
