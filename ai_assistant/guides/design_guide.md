# 📐 Design Guide

Design makes software understandable before it is implemented.

## 🧭 Principles

- Understand the problem before proposing a solution.
- Read relevant designs and public contracts, not implementation bodies.
- Reuse existing contracts where they fit.
- Use domain language, explicit types and meaningful value objects. Give entities identity only when the domain requires it.
- Define inputs, outputs, guarantees and invariants. Keep state, rules and knowledge with their owners.
- One capability, one interface. Let services orchestrate; isolate external providers behind interfaces.
- Design for success, failure and recovery, including state already changed when a dependency fails.
- Make important behavior and failures observable. Record useful signals, not every internal step.
- Introduce only what is needed.

## 📝 Communicate the design

| Representation | Purpose |
| --- | --- |
| Class diagrams | Structure, contracts and relationships |
| Sequence diagrams | Runtime interactions |
| Configuration | Settings and defaults |
| Failures | Causes and recovery |
| Physical structure | Modules and responsibilities |

Use accurate UML relationships, visibility, types and cardinalities. Write members as `+name: Type`. Separate overview from detail; keep each view understandable. Show the actual initiator in sequence diagrams.

Write for people. Use text and visuals only where they communicate knowledge. Link existing definitions instead of repeating them. Keep significant decisions with their owners.

## 📖 Learn by example

Explore the [existing designs](../../backend/docs/design/README.md) for relevant examples. Read what helps the problem at hand, not everything. Use the [project context](../../ZORBA.md#project-context) as your map.

## 🔄 Improve

Walk through representative acceptance scenarios, including failures. Check rendered diagrams for readability and agreement with their sources; regenerate exports when used.

Apply these principles when designing. Assess against the same principles when reviewing. Carry lasting lessons from review back into this guide.
