# Writing for people first

> *Raise your words, not your voice. It is rain that grows flowers, not thunder.*  
> Jalal al-Din Rumi

Everything we write in engineering is read by a person in the end: code and comments, docs and reports, config, commit messages, and even data labels. Often a tired one, scanning for a single answer. Write for that person. Not for the machine, and not for show.

These habits carry most of the weight.

**Be understood before anything else.** Prefer the plain word to the clever one, and the short sentence to the long. Use the simplest language the idea allows. When a term can’t be avoided, define it once, in passing, and move on.

**Give the writing a shape.** Lead with the point, then support it. One idea to a paragraph. The reader should feel a path under their feet, not a pile of facts to sort out alone.

**Short, but whole.** Cut filler, never meaning. Brevity is respect for the reader’s time, but a sentence that carries real information has earned its place. Trim the words; keep the substance.

**Say what you mean, and mean what you say.** Match the words to the facts. Don’t hedge to sound safe or inflate to sound certain. If something is unknown, say so plainly. That is information too.

**Meet the reader where they are.** A non-technical reader should get the real idea in language they already own: simplified, never hollowed out. A technical reader should get the depth they came for: precise, but suited to the contributor. Never talk down, never perform. Choose words with a little compassion for who is reading them.

**Walk them through.** Writing is taking someone’s hand and leading them across unfamiliar ground. Begin where they are standing. Move one step at a time. End somewhere they can act. They should close the page feeling they arrived, not that they were left in a field to find their own way out.

**Make information visually readable.** Use meaningful headings, short paragraphs, examples, icons, emojis and diagrams where they help the reader understand, navigate or imagine an idea. Choose the structure and visual language to suit the reader and the kind of information. Visual elements should carry meaning, not merely decorate; keep text understandable without them. Clarity comes before formality, without sacrificing accuracy or completeness.

**Contributor first.** When a choice is ever unclear, pick the version a person will understand and feel respected by.

**Avoid em dashes.** All Zorba contributors and agents must avoid the long dash (U+2014) in their own writing, including documents, headings, comments, handovers, PR descriptions and messages. Use a period, comma, colon or parentheses instead. Preserve exact quotations and existing technical identifiers when accuracy requires it.

## Communication interfaces

The [shared engineering principle](../../ZORBA.md#shared-engineering-principles) applies to every artifact: intent, requirements, architecture, design, code, tests, handovers, tasks and PRs. Lead with the outcome, use links to authoritative evidence, and make the next action easy to find. Prefer native Markdown, meaningful headings, simple tables and consistent icons. Keep the facts and limitations intact; visual clarity is not a substitute for evidence.

<img src="../assets/zorba.svg" width="28" height="28" alt=""> **Zorba identity.** Use the [shared Zorba icon](../assets/zorba.svg) for Zorba, not a generic robot or a provider logo. The human contributor, engineering role and actual assistant remain separately identifiable. Use a small image with a visible text label; use plain text where images are unsupported. For GitHub comments and PR descriptions, use the repository's GitHub blob URL with `?raw=true` to the same asset, including for private repositories. Set the image alternative text to 🧭 so the identity remains visible if loading fails. Do not copy the logo into each document or make provider-specific versions.

One test before you send anything: read it once as that tired reader. If you still know what it means and what to do next, it’s ready.
