# 🏛️ Sajelly Architecture

Sajelly helps workshop users record, review and manage customer and sale information through speech. A frontend communicates with one backend application that coordinates the Speech Model, Audio Decoder and storage.

## 🧭 System Views

<a id="3-the-system-in-four-views-c4"></a>

### 🌍 System Context

![System context](diagrams/C1_system_context.svg)

[Mermaid source](diagrams/C1_system_context.mmd)

<a id="2-system-boundary"></a>

### 📦 Containers

![Containers](diagrams/C2_containers.svg)

[Mermaid source](diagrams/C2_containers.mmd)

<a id="4-components-and-responsibilities"></a>

### 🧩 Components

![Backend components](diagrams/C3_components.svg)

[Mermaid source](diagrams/C3_components.mmd)

| Component | Responsibility |
| --- | --- |
| ⚙️ [Interaction Service](interaction_service.md) | Coordinates the voice interaction. |
| 🎵 [Audio Decoder](audio_decoder.md) | Decodes recordings into the requested audio format. |
| 🧠 [Speech Model](speech_model.md) | Understands speech and speaks supplied text. |
| 🗂️ Voice Interaction Store | Holds conversation state and drafts. |
| 🎙️ Recording Object Store | Stores binary audio recordings. |
| 💰 Financial Store | Stores confirmed customer and sale records through the Confirmation Service. |

The views show the target system. The first voice-interaction slice reviews unconfirmed information without saving financial records. The financial write path is not shown until confirmation is designed.

## 🔌 External dependencies

| Dependency | Purpose |
| --- | --- |
| FastAPI / Uvicorn | Backend HTTP application and server. |
| python-multipart | Recording uploads. |

Component-specific dependencies are documented with their components.

## 📚 References

- [Product definition](../product_definition.md)
- [System requirements](../requirements/system_requirements.md)
- [Architecture decisions](adrs/README.md)
