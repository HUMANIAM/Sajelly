# Notebook Import — design validation evidence

Scope: proposed `TASK-002`/`TASK-003` design on top of planning commit
`47d5569213c56d791c9ce156a9fe421f32b72e13`. Date: 2026-11-06.
This is documentation and diagram validation, not feature runtime verification.

## Executed

- Reviewed the engineer's exact foundation-scope and reviewer-confirmation
  answers against the requirement clarification and decision record.
- Checked local Markdown targets, requirement IDs, feature/task/dependency fields,
  unique class names, class-to-design references, and future test/scenario mappings
  through the existing `backend/.venv/bin/python` environment.
- Checked the revised PR graph for cycles: 12 nodes and 13 edges. F1/F2 are
  explicit approved foundation slices; the sample/provider gate remains visible.
- Checked 24 planned diagram classes, four sequence blocks and 22 planned test
  labels. These labels are not source definitions or executable tests.
- Installed Mermaid 11.17.2 only under `/tmp` and used its actual browser parser
  and renderer with cached local Chromium. The class diagram, four sequence
  diagrams, and PR dependency diagram all parsed and rendered successfully.
  Corrected Mermaid statement separators in message/note text after the first
  sequence-render attempt failed. The generated class SVG is included for review;
  other render outputs are temporary verification artifacts.
- Inspected the rendered class overview, its labels and relationships. Diagram
  rendering does not verify the depicted authorization or transaction behavior.
- Independent review identified four inconsistencies. Their resolutions and
  recheck appear in [design-review.md](design-review.md): foundational acceptance
  before later integration, complete DTOs, persisted extraction evidence/races,
  and resolved confirmation wording.
- `git diff --check` passes. No application or test source is included in this
  design change. Product intent and high-level architecture remain unchanged;
  the requirements change records the engineer's import-confirmation decision.

## Environment and limits

The host's existing Academy environment uses Python 3.9, while Sajelly declares
Python 3.11 or newer. Docker is accessible and local Python-development and
SQLite images exist. Those observations do not prove Sajelly startup:
its own environment, dependencies, database migrations and runnable app are
future foundation work. No container was started for application verification.

No runtime, authorization, image capture, SQLite transaction/concurrency,
real provider, handwriting accuracy, Android device, migration, test-suite or
E2E check ran. Representative real photos and expected results are absent;
sample/provider acceptance and measured targets remain explicit gates.

Existing CI filters target the other top-level backend/frontend products;
confirm actual workflow status after publication and state no checks if none
are scheduled. Do not claim a merge-result check or run the approval-controlled
full gate without separate authorization.

Contributor design review precedes implementation. No code implementation, final QA,
approved PR, authorized merge, or completed epic is claimed by this evidence.

## Class-diagram readability follow-up — 2026-11-15

The original single image parsed and rendered, but the supplied review screenshot
shows that its scale and transparent background made it difficult to read.
Rendering success alone was insufficient evidence of document readability.

- Replaced the single dense view with a selective service/repository overview
  and five focused detail views, linked from the [diagram index](diagrams/README.md).
  Full-size images and editable Mermaid sources are available for each view.
- Compared the detail sources with the original diagram at `b0df332`: all
  24 full class definitions and all 32 exact relationships are retained once
  across the detail views. Repeated boundary boxes point to their owning view.
  Planned classes remain explicitly planned; no source-definition links are invented.
- Parsed and rendered all six sources using Mermaid 11.17.2 and local Chromium.
  SVGs use native text, consistent font metrics, and an actual opaque white
  background rectangle. This also avoids clipped HTML labels in image previews.
- Inspected standalone-image previews on light and dark pages at an 850-pixel
  document width. The smallest rendered text is approximately 14 pixels in the
  extraction view; other views render at approximately 16–20 pixels. Full member
  names, relationship labels and multiplicities remain visible.
- Independent agent review checked all 12 light/dark previews, repeated the
  class/relationship comparison, and checked SVG backgrounds and document links.
  No blocking finding or design-semantic change was identified. Some cardinality
  labels intersect arrow lines but remain readable in the focused views.
- These checks concern diagram presentation and preservation of the proposed
  design. They provide no application-runtime or requirement-verification evidence.

## Contributor review correction and PR split — 2026-11-16

The engineer's review 5912285794 requested typed declarations, requirement and
architecture connections, domain explanations and smaller review units. The
42-file design PR is split into readiness, identity/access, photo extraction,
review/confirmation, verification handoff and shared engineering memory.

- Added 47 design-only classes across three standard-library Python modules.
  All 24 original diagram classes have real typed definitions. Protocol methods
  contain only ellipses; frozen DTOs do not implement JSON validation, database
  constraints, authorization or financial behavior. No runtime application is added.
- Compiled/imported the declarations and resolved their field/method annotations
  with the existing `backend/.venv` Python 3.9 environment. Every parameter and
  return is annotated. Sajelly's declared Python 3.11 runtime is not available
  here and is not claimed verified.
- Preserved all 32 original relationships, 19 public DTO contract rows, 10 route
  rows and four sequence blocks across the responsibility views/documents.
  Diagrams show selected typed members and link actual declarations; complete
  parameter signatures are in Python. Generic `classes-review` is replaced by
  `candidate-review-and-confirmation`.
- Rendered seven diagrams with Mermaid 11.17.2 and Chromium. Valid SVG namespace
  declarations retain native class links and opaque backgrounds. Inspected
  standalone light/dark previews at 850 pixels; text is approximately 13–20 pixels.
  The provider result has its own view so typed signatures do not crowd intake.
- Initial independent source review checked typed contracts, omission/null
  distinctions, current actor/version inputs and transaction/lease/replay rules.
  It found a provenance wording error: photo links are reusable, while candidate
  and decision links are unique. The wording was corrected before publication.
  The subsequent agent audit stopped at its service usage limit; final source,
  image, link and per-slice checks are owned by the publishing feature lead.
- Each intermediate branch is checked for local import/link consistency and
  compared with its direct parent. PR bodies, native stack and review replies
  carry the actual review order. Original PR history and review threads remain.

No real authentication, SQL, provider, image capture, concurrency or end-to-end
behavior is implemented or verified by these contracts. Contributor design approval
and later runtime acceptance remain outstanding.
