# Low-level design and review

Design is for the engineer who will build, test, review or maintain the software. Every human or AI acting as Designer follows this guide.

**Make the design simple, not incomplete.** Keep the information the reader needs. Remove repetition, unnecessary words and mechanics that belong elsewhere. Follow the [Writing Guide](writing_guide.md) and [Designer's working principles](../roles/design.md#3-working-principles).

## Structure the design document

Use the smallest set of views that explains the component. A simple change may need only a few of these.

| Section | What it communicates |
| --- | --- |
| References | Owning requirements and architecture. |
| Class diagrams | Interfaces, domain types and relationships. |
| Runtime interactions | Who initiates an operation, how components collaborate and what they return. |
| Alternative implementations | Purpose and how to select them. |
| Configuration | Settings, supported values and defaults. |
| Failures | What failed, why and how to recover. |
| Physical structure | Module paths and responsibilities, as an index to the code. |

Use short text for guarantees, decisions or constraints that a diagram cannot express. Link architectural dependencies and decisions rather than copying them. Keep verification plans and implementation work in the appropriate handover or test artifact.

### Class diagrams

- Start with the component interface and its contracts. Show its implementations and the domain types at the boundary. Do not expand internal domain structures in the overview.
- Expand the data model in a separate view when needed. Use `+member: Type` for public members, `-` for private members when relevant, and typed parameters and returns for operations. Show optional values and collections explicitly.
- Use the correct UML relationship and multiplicity. Distinguish composition, aggregation, association, dependency, inheritance and interface realization. Do not imply ownership where none exists.
- Each view must make sense on its own. Show the members needed to understand that view. Shared types may appear in connected views, but their definitions must agree. Expand nested types only where their details matter.
- Do not repeat a diagram as a table, code block or prose. Link the authoritative code contract when it exists.

### Sequence diagrams

Show the actual initiator, the component and its collaborators. Use domain operation names, meaningful inputs and results. Cover important success and failure paths. Keep external providers behind their adapter; callers depend on the component interface, not the provider protocol.

Use a diagram when it communicates relationships or behavior better than words. A short statement, a line with icons or a small table is enough for simple choices.

## Link the supporting files

Link authoritative requirements, architecture and existing source contracts. Identify planned module paths without broken links. Keep provider mechanics inside the adapter and implementation details at their owning source. Preserve essential design decisions; move deferred experiments and verification gaps to the handover.

Keep editable diagram sources with their exports when exports are used. Follow the project's diagram format convention. Regenerate exports when the source changes.

## Check what the reviewer sees

Read the rendered document at normal reading width. Check names, types, labels, cardinalities, arrow directions, clipping and layout. Split crowded diagrams. For exported images, check contrast in supported themes and compare with the editable source.

Walk through representative acceptance scenarios, including failure and state changes. Check that diagrams and contracts agree, ownership is clear and the design can be tested. Record missing evidence honestly; a design or declared interface does not prove working behavior.

## Owner and reviewer responsibilities

The author self-reviews before publishing. The reviewer checks the actual rendered document and its source against the approved requirements, architecture and [public contract guidance](documentation.md#document-code-as-a-contract).

Review one coherent section at a time. Discuss findings with the contributor before publishing agreed corrections, following the [review workflow](review_wow.md). Preserve reusable lessons in this guide, not in private agent memory.
