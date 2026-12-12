# 🧩 Backend Design

The backend connects voice interaction, audio decoding, speech interpretation and storage. See the [architecture](../../../docs/architecture/README.md#4-components-and-responsibilities) for the system view.

## 📐 Components

<a id="bounded-recording-decoding"></a>

| Component | Design and contracts |
| --- | --- |
| 🎵 Audio Decoder | [Design](../../../docs/architecture/audio_decoder.md) · [Public contract](../../src/speech_entry/audio_decoder.py) |
| 🧠 Speech Model | [Component and design references](../../../docs/architecture/speech_model.md) |
| ⚙️ Interaction Service | [Component](../../../docs/architecture/interaction_service.md) |
| 🗂️ Voice Interaction Store | [Storage decision](../../../docs/architecture/adrs/drafts/temporary-proposals.md) |
| 🌐 HTTP interface | [Existing route](../../src/speech_entry/route.py) · [Request contracts](../../src/speech_entry/schema.py) |

## 🧪 Verification

<a id="5-verification"></a>

[Backend tests](../../test/) · [Quality gates](../../../ai_assistant/guides/quality_gates.md)

## Implementation conventions

### Persistence models

- **SQLModel first.** Declare tables and their fields with SQLModel, as the WebAcademy backend does in its `model.py` files.
- **SQLAlchemy only for what SQLModel lacks.** SQLModel is a layer over SQLAlchemy. Use SQLAlchemy directly only for a capability SQLModel does not offer, such as a check constraint, and only in the model that needs it.

### FastAPI routes

- **Name what a route receives by its kind.** An `Annotated` alias for an injected dependency ends in `Dep`, such as `AudioModelDep`. One for a form-bound request ends in `Form`, such as `SaleDraftForm`. A function that provides a dependency is named `get_` and what it provides, such as `get_audio_model`.
- **Provide the interface.** A dependency provider returns the interface its consumers depend on, such as `AudioModel`, never one of its implementations or a union of them.

## 📚 Previous design

[Earlier combined backend design](https://github.com/HUMANIAM/WebAcademy/blob/bfdd7338c29a8ba74119ebf906296bdff38882b7/Sajelly/backend/docs/design/README.md) preserves the previous HTTP, storage and interaction proposals and diagrams. Use it as historical reference, not as the current contract. The owning requirements and component designs take precedence.
