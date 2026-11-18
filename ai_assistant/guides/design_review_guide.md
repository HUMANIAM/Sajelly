# Reviewing Sajelly design artifacts

Design artifacts should help an engineer follow one responsibility or workflow
at a time. This guide owns Sajelly's reusable design presentation and review
checks; [Notebook Import's lessons](../features/notebook-import/review_lessons.md)
record the incidents that informed them.

## Organize the design

- Provide one entry point linking Sajelly's requirements, responsibilities, diagrams, source inventory, and verification plan.
- Use a small overview and focused detail views. Split a diagram when its full content cannot be read at normal document width. Give each view a short review question.
- Give each class one owning detail view containing its full designed members. Boundary boxes identify their owning view; long explanations belong beside the diagram.
- When splitting views, preserve every class, member, relationship, direction, cardinality, and constraint. Identify intentional design changes for separate review.

## Keep sources and evidence connected

- Keep editable diagram sources beside generated review images, link both, and regenerate an image whenever its source changes.
- Link implemented classes to actual Sajelly definitions. Identify proposed locations as proposed; never fabricate a source link to missing code.
- Typed DTOs and behavior-free interfaces can support design review. State at the entry point that they are contracts, not implemented runtime behavior or validation evidence.
- Connect requirements, design elements, and planned checks. Add actual implementation and test references when they exist; a planned test name is not proof of acceptance.

## Check what the reviewer sees

1. Open the exported image on its own and in the intended document at normal reading width. Use about 850 pixels when no narrower target is specified; check light and dark surroundings where supported.
2. Read class names, members, labels, cardinalities, and arrow directions without zoom. Check for clipping, overlapping text, and invisible lines; split dense views further.
3. Give static images an opaque, contrasting background. Verify the exported SVG paints that background and text fits its boxes with the actual font and labels.
4. Compare the image with its source and verify ownership, design preservation, and navigation. A reviewer other than the author examines the exported result as well as the source diff.
5. Record the revision, rendering tool/version, viewing conditions, result, and limitations in the feature's existing validation evidence. Presentation checks do not prove application behavior.

## Hand off for engineering review

Keep each PR focused on one review decision. Use Sajelly's
[PR description contract](../../docs/contribution/pr_description_guide.md#description-contract)
for the summary, review path, verification, and review status. File comments
briefly explain each file's change; rendering details belong in the relevant
validation evidence.
