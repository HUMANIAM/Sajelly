# Speech Entry — artifact verification

Status: author checks for a documentation proposal; awaiting independent
engineering review of requirements, contracts, and the actual exported images.
This report does not close requirements/design approval or runtime acceptance.

## Checked snapshot

Checked on 19 November 2026 against the proposal based on merged commit
`e72478e0c5a190c2bf44a4c3328131746e59cec3`. The final publication commit is
identified in Git/PR metadata. The content fingerprint below identifies the
checked requirements, analysis, design, plan, and all five diagram pairs;
this evidence file is excluded to avoid a self-referential hash.

Fingerprint: 9aae22da65529a8cb5b39a153ae6893d82acbba7e98b18f3bc9a1c2e869de2e0.

## Results

| Check | Result and scope |
| --- | --- |
| Requirements and product traceability | Author compared all seven proposed speech requirements with the seven product needs and four fixture expectations; unresolved policies remain D1–D7, not approved decisions |
| Source inventory | Only health runtime exists; every new class/path is explicitly proposed; no code, test cases, dependencies, or runtime configuration changed |
| Artifact navigation | Local links, heading destinations, image/source pairs, and requirement references checked; planned paths are plain text |
| Diagram render | Mermaid CLI 12.2.0 successfully rendered five sources; a first sequence parse error was corrected before export |
| Standalone visual review | Opened all five exported views as 850px-wide images using Chrome 149.0.7827.53; read members, labels, relationship counts, and arrows |
| Document visual review | Rendered the design Markdown locally with marked and Chrome; checked all five embedded images at 850px on light and dark surroundings |
| Readability correction | A long class note made the confirmation image too wide; shortened the note, regenerated, and inspected the corrected view. All full members and constraints remain in the owning view or adjacent contract text |
| Opaque background | Every exported SVG contains a painted white background rectangle, independent of viewer CSS |
| Design walkthrough | Challenged empty/missing patches, pronoun-only and wrong-name corrections, revisions, pending work, expired attempts, concurrent duplicate names, commit failure, and lost responses against the stated contracts |
| Diff scope | Whitespace and staged-scope inspection before commit; only documentation and diagram artifacts included |

Browser screenshots are temporary inspection outputs, not additional canonical
diagram sources. The committed SVG is the review image; the adjacent `.mmd`
owns its classes/interactions. Images were regenerated after source edits.

## Rendering recipe

Use Mermaid CLI 12.2.0 with a Chrome/Puppeteer executable. Render each `.mmd` to
its adjacent `.svg`, with white background and this Mermaid configuration:

```json
{
  "theme": "base",
  "themeVariables": {
    "fontSize": "16px", "fontFamily": "Arial",
    "primaryColor": "#edf4ff", "primaryTextColor": "#172033",
    "primaryBorderColor": "#35567b", "lineColor": "#35567b",
    "secondaryColor": "#f3f6fa", "tertiaryColor": "#ffffff",
    "background": "#ffffff"
  },
  "class": {"hideEmptyMembersBox": true},
  "sequence": {
    "useMaxWidth": false, "wrap": true, "width": 170,
    "actorMargin": 20, "messageMargin": 25
  }
}
```

After rendering, insert an SVG `rect` as the root's first child, with x/y/width/
height equal to the root viewBox and fill `#ffffff`. This is export normalization,
not a change to diagram semantics. Reopen both standalone and embedded results
at 850px after every regeneration. The temporary renderer added no repository
dependency or executable source.

To reproduce the fingerprint, from the repository root, compute SHA-256 for
`Sajelly/docs/system_requirements.md`, this directory's `analysis.md`, `design.md`,
`execution-plan.md`, and every file in `diagrams/`. Sort their repository-relative
paths lexically, form one UTF-8 line per file as `<sha256>  <path>\n`, concatenate,
and SHA-256 that text.

## Limits and handover

- No speech-provider execution, application flow, storage restart, race, or save
  behavior was run; none is implemented. Planned checks are in the
  [verification matrix](execution-plan.md#verification-matrix).
- No application tests were added or modified. CI results for the published
  revision belong in the PR body; health CI cannot establish speech correctness.
- The local Markdown preview checks document presentation, not GitHub's complete
  page styling. The linked SVG exports themselves were inspected.
- Author checks are not independent approval. Ibrahim or another engineer must
  inspect the actual images and diff, decide D1–D7, and record review outcomes.
  Publication is the handoff for that review, not implementation authorization.
