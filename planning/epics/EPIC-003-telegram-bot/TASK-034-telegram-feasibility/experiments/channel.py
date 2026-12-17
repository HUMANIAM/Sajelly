"""The boundary between a client and Telegram.

A client, such as Sajelly or Zorba, describes what it wants to say with the
neutral message types below. The channel turns them into Telegram messages and
turns Telegram updates back into incoming messages and button clicks. Clients
never see Bot API names; the channel never knows what a message means.

Requirements: TG-001 (send), TG-002 (receive) and TG-003 (failures, raised by
telegram_api) in ../../../../tools/telegram_bot/docs/requirements.md.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Any, Literal

from telegram_api import BotApi, UnusableReply


class Tone(Enum):
    """How strongly a button stands out; Telegram shows it as a color."""

    NEUTRAL = None
    PRIMARY = "primary"
    POSITIVE = "success"
    NEGATIVE = "danger"


class Align(Enum):
    """Column alignment relative to the reading direction."""

    START = "start"
    CENTER = "center"
    END = "end"


@dataclass(frozen=True)
class Button:
    label: str
    action: str  # Returned unchanged when the user clicks; 1-64 bytes.
    tone: Tone = Tone.NEUTRAL


@dataclass(frozen=True)
class Heading:
    text: str


@dataclass(frozen=True)
class Paragraph:
    text: str
    strong: bool = False


@dataclass(frozen=True)
class Row:
    cells: tuple[str, ...]  # An empty string leaves its cell blank.
    strong: bool = False  # Stands out, such as the amount still owed.


@dataclass(frozen=True)
class Section:
    """A row across the whole table that titles the rows below it."""

    title: str


@dataclass(frozen=True)
class Table:
    header: tuple[str, ...]
    rows: tuple[Row | Section, ...]
    align: tuple[Align, ...]  # One entry per column.


@dataclass(frozen=True)
class Divider:
    pass


Block = Heading | Paragraph | Table | Divider
ButtonRows = tuple[tuple[Button, ...], ...]


@dataclass(frozen=True)
class Text:
    text: str
    buttons: ButtonRows = ()


@dataclass(frozen=True)
class Card:
    """Structured content with optional buttons, such as an account summary."""

    blocks: tuple[Block, ...]
    buttons: ButtonRows = ()
    right_to_left: bool = False


@dataclass(frozen=True)
class Voice:
    audio: bytes  # OGG/Opus, the format Telegram records voice notes in.
    caption: str = ""


Message = Text | Card | Voice


@dataclass(frozen=True)
class Sent:
    chat_id: int
    message_id: int


@dataclass(frozen=True)
class Sender:
    user_id: int
    chat_id: int | None  # None when Telegram did not include the chat.
    private: bool


@dataclass(frozen=True)
class IncomingText:
    sender: Sender
    message_id: int
    text: str


@dataclass(frozen=True)
class IncomingVoice:
    sender: Sender
    message_id: int
    file_id: str
    duration_seconds: int
    size: int | None


@dataclass(frozen=True)
class Click:
    sender: Sender
    message_id: int | None  # The message holding the button, when known.
    action: str
    click_id: str


@dataclass(frozen=True)
class Unsupported:
    """An update the probe does not interpret; reported, never dropped silently."""

    sender: Sender | None
    kind: str


Incoming = IncomingText | IncomingVoice | Click | Unsupported
ButtonPlacement = Literal["inside", "below"]


class TelegramChannel:
    """Sends client messages to Telegram and receives what users send back.

    `card_buttons` chooses where a card's buttons appear: "inside" the rich
    message or "below" it as an inline keyboard. The experiment compares both.
    """

    def __init__(self, api: BotApi, card_buttons: ButtonPlacement = "inside") -> None:
        self._api = api
        self._card_buttons = card_buttons
        self._next_update = 0

    def bot_name(self) -> str:
        me = self._api.call("getMe", {}, repeatable=True)
        return str(me.get("username") or me.get("first_name", ""))

    def send(self, chat_id: int, message: Message) -> Sent:
        """TG-001: send a message; return its identity once Telegram accepts it."""
        if isinstance(message, Voice):
            params: dict[str, Any] = {"chat_id": chat_id}
            if message.caption:
                params["caption"] = message.caption
            result = self._api.call(
                "sendVoice",
                params,
                repeatable=False,
                files={"voice": ("voice.ogg", message.audio, "audio/ogg")},
            )
        elif isinstance(message, Card):
            result = self._api.call(
                "sendRichMessage",
                {"chat_id": chat_id, **self._card_params(message)},
                repeatable=False,
            )
        else:
            result = self._api.call(
                "sendMessage",
                {"chat_id": chat_id, **_text_params(message)},
                repeatable=False,
            )
        return _sent(result)

    def replace(self, sent: Sent, message: Text | Card) -> None:
        """Replace the content and buttons of a message sent earlier."""
        params: dict[str, Any] = {
            "chat_id": sent.chat_id,
            "message_id": sent.message_id,
        }
        params |= (
            self._card_params(message)
            if isinstance(message, Card)
            else _text_params(message)
        )
        # An edit without reply_markup could keep the old keyboard.
        params.setdefault("reply_markup", {"inline_keyboard": []})
        self._api.call("editMessageText", params, repeatable=False)

    def receive(self, wait_seconds: int) -> list[Incoming]:
        """TG-002: return new messages and clicks, each once, in arrival order.

        Waits up to `wait_seconds` for the first one. Asking again confirms
        everything returned before.
        """
        updates = self._api.call(
            "getUpdates",
            {
                "offset": self._next_update,
                "timeout": wait_seconds,
                "allowed_updates": ["message", "callback_query"],
            },
            repeatable=True,
            wait_seconds=wait_seconds,
        )
        if not isinstance(updates, list):
            raise UnusableReply("getUpdates did not return a list")
        incoming: list[Incoming] = []
        for update in updates:
            self._next_update = max(self._next_update, update["update_id"] + 1)
            try:
                incoming.append(_incoming(update))
            except (KeyError, TypeError):
                incoming.append(Unsupported(None, "unreadable update"))
        return incoming

    def skip_waiting(self) -> int:
        """Forget updates that arrived before now; return how many were skipped."""
        skipped = 0
        while updates := self._api.call(
            "getUpdates",
            {"offset": self._next_update, "timeout": 0},
            repeatable=True,
        ):
            skipped += len(updates)
            self._next_update = updates[-1]["update_id"] + 1
        return skipped

    def acknowledge(self, click: Click, notice: str = "") -> None:
        """Tell Telegram the click was handled, so the button stops loading."""
        params: dict[str, Any] = {"callback_query_id": click.click_id}
        if notice:
            params["text"] = notice
        self._api.call("answerCallbackQuery", params, repeatable=False)

    def fetch_voice(self, voice: IncomingVoice) -> bytes:
        """Download a received voice message completely, or raise a failure."""
        file = self._api.call("getFile", {"file_id": voice.file_id}, repeatable=True)
        file_path = file.get("file_path")
        if not file_path:
            raise UnusableReply("Telegram did not provide a download path")
        return self._api.download(file_path, file.get("file_size", voice.size))

    def _card_params(self, card: Card) -> dict[str, Any]:
        blocks = [_block(block, card.right_to_left) for block in card.blocks]
        params: dict[str, Any] = {}
        if card.buttons and self._card_buttons == "inside":
            blocks += [
                {
                    "type": "buttons",
                    "buttons": [_button(button) for button in row],
                    "align": "center",
                }
                for row in card.buttons
            ]
        elif card.buttons:
            params["reply_markup"] = _keyboard(card.buttons)
        params["rich_message"] = {"blocks": blocks, "is_rtl": card.right_to_left}
        return params


def _text_params(text: Text) -> dict[str, Any]:
    params: dict[str, Any] = {"text": text.text}
    if text.buttons:
        params["reply_markup"] = _keyboard(text.buttons)
    return params


def _block(block: Block, right_to_left: bool) -> dict[str, Any]:
    match block:
        case Heading(text):
            return {"type": "heading", "text": text, "size": 2}
        case Paragraph(text, strong):
            rich: Any = {"type": "bold", "text": text} if strong else text
            return {"type": "paragraph", "text": rich}
        case Table(header, rows, align):
            sides = [_side(column, right_to_left) for column in align]
            columns = list(zip(header, sides, strict=True))
            cells = [[_cell(text, side, header=True) for text, side in columns]]
            cells += [_row(row, sides) for row in rows]
            return {"type": "table", "cells": cells, "is_bordered": True}
        case Divider():
            return {"type": "divider"}


def _highlighted(text: str) -> dict[str, Any]:
    # Marked text is highlighted: the only color rich text offers.
    return {"type": "bold", "text": {"type": "marked", "text": text}}


def _side(align: Align, right_to_left: bool) -> str:
    if align is Align.CENTER:
        return "center"
    at_start = align is Align.START
    return "right" if at_start == right_to_left else "left"


def _row(row: Row | Section, sides: list[str]) -> list[dict[str, Any]]:
    if isinstance(row, Section):
        section = _cell(row.title, sides[0], header=True)
        section["colspan"] = len(sides)
        return [section]
    return [
        _cell(text, side, strong=row.strong)
        for text, side in zip(row.cells, sides, strict=True)
    ]


def _cell(
    text: str, side: str, header: bool = False, strong: bool = False
) -> dict[str, Any]:
    cell: dict[str, Any] = {"align": side, "valign": "middle"}
    if text:  # Telegram shows a cell without text as blank.
        cell["text"] = _highlighted(text) if strong else text
    if header:
        cell["is_header"] = True
    return cell


def _button(button: Button) -> dict[str, Any]:
    rich: dict[str, Any] = {"text": button.label, "callback_data": button.action}
    if button.tone.value:
        rich["style"] = button.tone.value
    return rich


def _keyboard(rows: ButtonRows) -> dict[str, Any]:
    return {"inline_keyboard": [[_button(button) for button in row] for row in rows]}


def _sent(result: Any) -> Sent:
    try:
        return Sent(result["chat"]["id"], result["message_id"])
    except (KeyError, TypeError):
        raise UnusableReply("accepted reply did not identify the message") from None


def _incoming(update: dict[str, Any]) -> Incoming:
    if message := update.get("message"):
        sender = _sender(message.get("from"), message.get("chat"))
        if sender and "text" in message:
            return IncomingText(sender, message["message_id"], message["text"])
        if sender and (voice := message.get("voice")):
            return IncomingVoice(
                sender,
                message["message_id"],
                voice["file_id"],
                voice["duration"],
                voice.get("file_size"),
            )
        return Unsupported(sender, "message without text or voice")
    if query := update.get("callback_query"):
        # A click may point to an inaccessible message or to none at all.
        source = query.get("message") or {}
        sender = _sender(query.get("from"), source.get("chat"))
        if sender and "data" in query:
            return Click(sender, source.get("message_id"), query["data"], query["id"])
        return Unsupported(sender, "click without action data")
    kinds = [key for key in update if key != "update_id"]
    return Unsupported(None, kinds[0] if kinds else "empty update")


def _sender(user: dict[str, Any] | None, chat: dict[str, Any] | None) -> Sender | None:
    if not user:
        return None
    chat = chat or {}
    return Sender(user["id"], chat.get("id"), chat.get("type") == "private")
