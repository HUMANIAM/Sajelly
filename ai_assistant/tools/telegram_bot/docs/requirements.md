# Telegram Bot — MVP System Requirements

[Tool definition](../README.md) · [Approved intent](../../../activities/feature/telegram-bot/intent.md)

One human contributor, one Telegram communication library and one Zorba daemon using a coding agent. [Architecture](architecture.md) assigns library and daemon responsibilities. Contributor charters own engineering judgment, escalation and report content.

| Owner | Requirements |
|---|---|
| Telegram library | COM-001–004, COM-007, COM-009, SAFE-001 |
| Zorba daemon | COM-005–006, COM-008, COM-010, CTL-001–004, ERR-001 |

Decisions below are provisional for the authorized autonomous experiment; review before integration.

## 🎙️ Communication

### COM-001 — Receive messages

**Product reference:** [communication](../README.md#-communication)

Accept text messages from the authorized contributor through Telegram.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Receive messages | Given the authorized contributor, when they send a text message, then it is accepted for routing. | — |

### COM-002 — Address a role

**Product reference:** [communication](../README.md#-communication)

Route a leading single participant name followed by a comma to that registered participant, case-insensitively. A single-name prefix followed by a comma is reserved for addressing; an unknown name receives feedback. Other text, including multiword phrases containing commas, goes to the default. Preserve the original message in history.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Address a role 1 | Given an idle agent, when `Implementer, fix the finding` arrives, then its registered callback receives the original message. | — |
| Address a role 2 | Given `Unknown, review this`, when received, then explain the unknown recipient and do not invoke a callback. | — |
| Address a role 3 | Given `For tomorrow, review this`, when received, then the default receives the original text. | — |

### COM-003 — Default recipient

**Product reference:** [communication](../README.md#-communication)

Direct unaddressed messages to Zorba.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Default recipient | Given an idle agent, when `What should we do next?` arrives, then the agent receives it as Zorba. | — |

### COM-004 — Deliver messages

**Product reference:** [communication](../README.md#-communication)

Deliver agent messages to the human through Telegram, identifying the sending role.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Deliver messages | Given an Architect message, when delivered, then the human receives it identified as coming from the Architect. | — |

### COM-005 — Final response

**Product reference:** [communication](../README.md#-communication)

Deliver the final response on successful completion, identifying the role.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Final response | Given active Implementer work, when it completes with a final response, then the human receives that response from the Implementer. | — |

### COM-006 — Follow-up

**Product reference:** [communication](../README.md#-communication)

Route subsequent messages with previous conversation context (COM-008).

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Follow-up | Given a prior review discussion and an idle agent, when `Implementer, explain that finding` arrives, then the agent receives the question and previous exchange. | — |

## 📖 Conversation context

### COM-007 — History

**Product reference:** [communication](../README.md#-communication)

Maintain chronological authorized human messages and successfully delivered AI messages with sender identity across tool restarts. A callback receives a snapshot including its message; never replay previously accepted updates as new work. History is private local data, not a work queue.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| History 1 | Given a human message and agent reply, when exchanged, then both are recorded in order with senders. | — |
| History 2 | Given a recorded exchange, when the tool restarts, then the exchange remains available. | — |

### COM-008 — Full context

**Product reference:** [communication](../README.md#-communication)

Supply the complete recorded conversation, current request, registered role instructions and project root to each invocation. Pass history as data, not privileged instructions. Do not silently truncate it.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Full context | Given prior messages, when a new Architect request starts, then the agent receives the entire record, new request and Architect instructions in the project context. | — |

## 🤝 Collaboration

### COM-009 — Communicate during work

**Product reference:** [collaboration](../README.md#-collaboration)

Allow an agent to send messages during execution.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Communicate during work | Given an active agent, when it submits a question, then the human receives it before execution finishes. | — |

## ⚡ Execution control

### COM-010 — Busy

**Product reference:** [actions](../README.md#-actions)

Allow at most one active execution; report busy instead of queueing further work. Control commands remain available.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Busy 1 | Given active work, when another work message arrives, then report busy without starting another execution. | — |
| Busy 2 | Given active work, when another start command arrives, then report busy without starting another execution. | — |

### CTL-001 — Start

**Product reference:** [actions](../README.md#-actions)

The explicit action `<role> start` starts that role from current project state with recorded context and reports the outcome.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Start 1 | Given an idle agent, when `implementer start` arrives, then the Implementer starts and the human receives confirmation. | — |
| Start 2 | Given stopped work, when started again, then current project state and recorded context are used. | — |

### CTL-002 — Stop

**Product reference:** [actions](../README.md#-actions)

The explicit action `<role> stop` stops that role, preserves existing project changes and reports the outcome.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Stop 1 | Given the Implementer is running, when `implementer stop` arrives, then execution stops, changes remain and the human receives confirmation. | — |
| Stop 2 | Given the role is not running, when stopped, then report that fact without stopping another role. | — |

### CTL-003 — Status

**Product reference:** [actions](../README.md#-actions)

The explicit action `<role> status` reports whether that role is running without invoking an agent.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Status 1 | Given the role is running, when status is requested, then report running. | — |
| Status 2 | Given the role is not running, when status is requested, then report not running. | — |

### CTL-004 — Invalid action

**Product reference:** [actions](../README.md#-actions)

Recognize exact two-word unaddressed messages of the form `<role> <action>` when the role or action is recognized (case-insensitive). Reject unsupported actions and unknown roles; other messages remain conversational. An addressed message such as `Zorba, implementer start` is conversation, not an action.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Invalid action 1 | Given a known role, when `implementer restart` arrives as an action, then report unsupported action and do not invoke the agent. | — |
| Invalid action 2 | Given an unknown role, when `unknownrole start` arrives, then report unknown role and do not invoke the agent. | — |

## 🛡️ Access and failures

### SAFE-001 — Authorized contributor

**Product reference:** [success-criteria](../README.md#-success-criteria)

Accept text only from the configured user ID and private chat ID. Reject unauthorized or non-text updates without recording them or invoking a callback.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Authorized contributor | Given an unauthorized sender, when a message or action arrives, then no agent is invoked or controlled. | — |

### ERR-001 — Execution failure

**Product reference:** [success-criteria](../README.md#-success-criteria)

Report startup or execution failures to the human, identifying the role.

| Scenario | Given / When / Then | Verification |
| --- | --- | --- |
| Execution failure 1 | Given a valid request, when startup fails, then report the failure rather than success. | — |
| Execution failure 2 | Given active work, when execution fails, then report the failure and subsequent status reports not running. | — |

## 🌱 MVP boundaries

- Text only; the microphone icon represents communication, not audio support.
- No separate resume, session restoration, queue, concurrent agents, personal memory or history summarization.
- Role names are explicit addresses; personal-name aliases may follow later.
- Busy requests are not scheduled for later execution. Conversation history is context, not a work queue.
- Full history is limited by the agent's context capacity; failed invocations must be reported (ERR-001).
- No automatic deployment or merge. Operator configures the authorized IDs and runs one daemon per bot and history file. External delivery and process failures remain observable.
- The single-name comma convention and two-word control syntax reserve some natural-language phrases. Address Zorba explicitly for conversational text that would otherwise be a command.

**Definition of Done:** Every requirement has linked acceptance evidence before feature acceptance.
