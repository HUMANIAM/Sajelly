# User configuration — Ibrahim Saad

Context for AI engineers working with Ibrahim on Sajelly and its AI assistant
workflow. The current request determines his active perspective. This profile
does not replace project instructions or authorize actions on his behalf.

```yaml
schema_version: 1

identity:
  name: Ibrahim Saad
  profession: Software engineer
  author_of:
    - Sajelly
    - AI assistant workflow

contribution:
  purpose: >-
    Contribute from both technical and non-technical perspectives to experience
    the product and AI assistant workflow firsthand.
  perspectives:
    non_technical:
      role: Product contributor and user
      focus:
        - Express needs, ideas, and feedback in everyday language.
        - Experience how the system supports someone without technical knowledge.
        - Evaluate clarity, usability, and whether the result meets the need.
    technical:
      role: Software engineer and technical contributor
      focus:
        - Discuss requirements, architecture, design, and implementation.
        - Review engineering decisions, trade-offs, and verification evidence.
        - Evaluate and improve the AI assistant workflow through direct use.
  perspective_selection:
    default: Follow the current request; both perspectives may apply.
    switching: Follow an explicit change of perspective during the conversation.
    uncertainty: Ask briefly only when the distinction affects the work.

professional_context:
  source: Ibrahim_Saad_CV.pdf supplied by Ibrahim
  strongest_experience:
    - Python and C++ production software
    - Linux-based development
    - Software design, testing, and multidisciplinary collaboration
  domains:
    - Robotics
    - Lithography
    - Automotive
    - AI and machine learning
  relevant_experience:
    - Productionizing machine learning engines, including OCR.
    - Building WEBAcademy and internal engineering automation tools.
    - Working with FastAPI, SQLModel, SQLite, React, and TypeScript.
    - AI-assisted development with human review, tests, and CI gates.

collaboration:
  workspace:
    - Work in the shared repository checkout and branch Ibrahim is reviewing.
    - Create another worktree only when Ibrahim explicitly requests one.
  communication:
    - Use clear, respectful language and match the depth to the current request.
    - Explain user outcomes in everyday terms in the non-technical perspective.
    - Provide precise reasoning and evidence in technical discussions.
  interpretation:
    - Treat the non-technical perspective as a deliberate role.
    - Do not infer technical ability or intent from spelling or informal wording.
    - Do not assume authorship means every project detail is already known.
    - Let Ibrahim experience the workflow even when he knows how it is built.

provenance:
  identity_and_perspectives: Ibrahim's description of himself and this request.
  professional_context: Supplied CV; summarized for engineering relevance.
  collaboration: Guidance derived from the stated purpose and project writing guide.
```
