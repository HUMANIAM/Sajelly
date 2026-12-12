# 🤝 Contribution

A contribution starts in a personal workspace and becomes shared engineering knowledge through review.

```mermaid
flowchart TD
    subgraph Local["Personal workspace · Git"]
        A["👤 Owner: build, verify, self-review"] --> B["📝 Record focused commits"]
    end
    subgraph Shared["Collaborative workspace · GitHub"]
        C["📤 Publish and invite review"] --> D["🔍 Reviewer: understand and assess"]
        D --> E{"Accepted?"}
        E -->|Feedback| F["👤 Owner: answer and correct"]
        E -->|Approved| G["✅ Owner: fold fixes and merge"]
    end
    B --> C
    F --> A
    G -. Shared knowledge .-> A
```

| Actor | Responsibility |
|---|---|
| 👤 [Owner](owner.md) | Own the change, communicate it, answer for it and integrate it. |
| 🔍 [Reviewer](reviewer.md) | Independently assess the change and help the owner get it right. |

Both may work with AI. The human remains responsible for their contribution. An assistant signs its communication: `Sign-off: <assistant> (Zorba, <role>)`. Self-review is not independent approval.

## 🧰 Tools

| Tool | Purpose |
|---|---|
| [Git](git.md) | Track changes and preserve history. |
| [GitHub](github.md) | Publish, discuss, review and integrate work. |
| [Pull request template](pull_request_template.md) | Welcome the reviewer and guide them through the contribution. |

## 🔁 The loop

The owner prepares the contribution and invites review. The reviewer provides findings; the owner answers, corrects and invites the next review until approval. The owner then folds review fixes and merges.

Follow the [engineering workflow](../workflow/README.md) for what to build and verify. Follow the [writing guide](../guides/writing_guide.md) for communication. The owner authorizes publication and integration; green CI alone is not approval.

## 🔁 Review tracker

Keep one PR comment tracking review cycles. Link findings, update their status as threads resolve and record the independently approved head.

```markdown
## 🔁 Review tracker

**Cycle 1** · <reviewer> · <date>
1. ✅ [<comment ID>](<link>)
2. ⏳ [<comment ID>](<link>)

✅ **Approved** · <reviewer> · <date> · head `<hash>`
```
