# ⚙️ Interaction Service

The Interaction Service coordinates customer and sale interactions. It owns application policies and delegates decoding and speech processing to other components. It produces unconfirmed information; it does not save financial records.

## 🧩 Dependencies

| Component | Purpose |
| --- | --- |
| 🎵 [Audio Decoder](audio_decoder.md) | Decode recordings within the supplied duration limit. |
| 🧠 [Speech Model](speech_model.md) | Understand speech and speak supplied text. |

The service depends on component contracts, not on PyAV, FFmpeg or external speech provider APIs. Voice interaction storage will be detailed when its architecture is addressed.

## 🎙️ Recording policy

The Interaction Service enforces [VOICE-005](../requirements/voice_interaction.md#voice-005--record-customer-information):

| Constraint | Policy |
| --- | --- |
| Encoded size | 1 to 2,000,000 bytes (2 MB), inclusive. |
| Captured audio duration | Greater than zero, at most 180 seconds. |
| Accepted source containers | WebM and Matroska. |

Check encoded size before decoding. Supply the duration limit and the format required by the Speech Model to the Audio Decoder. Check the returned source container before invoking the Speech Model.

## 📚 References

- [Requirements: Voice interaction](../requirements/voice_interaction.md)
- [ADR: Server-side recording checks](adrs/voice-invocation/server-side-recording-checks.md)
- [Backend low-level design](../../backend/docs/design/README.md)
