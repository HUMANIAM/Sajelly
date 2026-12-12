# 💬 Telegram engineering communication

## 🌍 Purpose

Enable human and AI engineers to communicate and collaborate as members of one engineering team.

## 👥 Contributors

Human contributors communicate, review work and make engineering decisions. AI contributors perform engineering work, share findings and ask for input. Each contributor has a role and responsibilities, including Zorba as the Intent Engineer.

## 💬 Communication

Contributors can send and receive messages and address one another by name or role. Telegram is the first communication channel.

For example, `Implementer, what are you working on?` addresses the Implementer. Unaddressed conversation reaches Zorba. An AI contributor can also initiate a message to a human contributor.

## ⚡ Actions

Authorized contributors can control agent execution using explicit commands. The Zorba daemon owns these actions; the communication library only transports and routes messages. Actions are deterministic and do not require AI reasoning.

| Action | Example | Outcome |
|---|---|---|
| Start | `implementer start` | Start work with the current project state. |
| Stop | `implementer stop` | Stop ongoing execution. |
| Status | `implementer status` | Report the current execution state. |

An unrecognized action receives a clear explanation instead of being executed.

## 🤝 Collaboration

Contributors communicate to clarify questions, discuss findings and resolve disagreements. When disagreement remains unresolved, the owner escalates it to the initiator according to Zorba's engineering rules.

The tool enables this communication; it does not own engineering review or decision-making policy.

## 🌱 First MVP

- One human contributor and one Telegram bot.
- One Codex CLI agent that can play different engineering roles.
- Two-way communication and basic execution control.

Starting again works from the existing project state. A separate resume action or session-restoration mechanism is not needed. Multiple simultaneous agents, advanced orchestration, personal profiles, goals and memory are outside the first MVP.

### MVP at a glance

```mermaid
flowchart TD
    H["👤 Human contributor"]
    T["💬 Telegram bot"]
    subgraph C["Codex CLI — one agent, different roles"]
        direction TB
        R["Active engineering role"]
        Z["Zorba / Intent Engineer"]
        P["Product Engineer"]
        S["System Analyst"]
        A["Architect"]
        D["Designer"]
        I["Implementer"]
        TE["Tester"]
        V["DevOps Engineer"]
        RE["Reviewer (review responsibility)"]
        R -.-> Z & P & S & A & D & I & TE & V & RE
    end
    H <-->|Messages and actions| T
    T <-->|Trigger agent and exchange messages| R
```

The roles are hats worn by the same coding agent, not separate running processes. Review is a responsibility performed by contributors, not an additional dedicated agent. This is a product-level view, not an implementation design.

## ✅ Success criteria

The contributor can communicate with the AI engineer through Telegram, control its execution, and receive engineering messages without interacting directly with the terminal.

The tool is useful in real engineering work from its first release.

[Requirements](docs/requirements.md) · [Architecture](docs/architecture.md) · [Design](docs/design.md)
