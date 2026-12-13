"""Zorba's scripted engineering handover, with fixed data.

Shows that a second client uses the same channel with different content:
a handover card with Approve and Request changes. No PR is touched and no
agent is invoked. See the static examples in README.md.
"""

from channel import (
    Button,
    Card,
    Click,
    Divider,
    Heading,
    Incoming,
    IncomingText,
    Paragraph,
    Sent,
    TelegramChannel,
    Text,
    Tone,
)

_HANDOVER = (
    Heading("🧭 TASK-LAB: Review Telegram communication"),
    Paragraph("Status: awaiting review"),
    Paragraph("Evidence: sample message received."),
)
_BUTTONS = (
    (
        Button("✅ Approve", "zorba:approve", Tone.POSITIVE),
        Button("🔁 Request changes", "zorba:request-changes", Tone.NEGATIVE),
    ),
)


def handover_card(outcome: str | None = None) -> Card:
    if outcome:
        return Card((*_HANDOVER, Divider(), Paragraph(outcome, strong=True)))
    return Card(_HANDOVER, _BUTTONS)


class ZorbaHandover:
    """One scripted handover conversation with one reviewer."""

    def __init__(self, channel: TelegramChannel, chat_id: int) -> None:
        self._channel = channel
        self._chat_id = chat_id
        self._card: Sent | None = None
        self._awaiting_comment = False

    def start(self) -> None:
        self._card = self._channel.send(self._chat_id, handover_card())

    def handle(self, incoming: Incoming) -> bool:
        """React to one message or click; return True when the handover ends."""
        match incoming:
            case Click(action="zorba:approve"):
                self._channel.acknowledge(incoming, "Approved")
                self._close("✅ Approved. Simulated: no PR was changed.")
                return True
            case Click(action="zorba:request-changes"):
                self._channel.acknowledge(incoming)
                self._close("🔁 Changes requested.")
                self._awaiting_comment = True
                self._say("📝 Write your review comment.")
            case Click():
                self._channel.acknowledge(incoming)
            case IncomingText(text=text) if self._awaiting_comment:
                self._say(f"📝 Comment received: {text}\nSimulated: no PR was changed.")
                return True
        return False

    def _say(self, text: str) -> None:
        self._channel.send(self._chat_id, Text(text))

    def _close(self, outcome: str) -> None:
        if self._card:
            self._channel.replace(self._card, handover_card(outcome))
