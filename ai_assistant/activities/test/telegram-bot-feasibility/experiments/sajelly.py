"""Sajelly's scripted entry review, with fixed synthetic data.

The user speaks or writes an entry. Sajelly answers with the spoken summary and
the account card: play, confirm, correct and cancel. Any later voice or text
message is a correction; Sajelly answers with the scripted correction audio and
the corrected card. Nothing is understood by a model and nothing is saved.
"""

from dataclasses import dataclass, replace
from enum import Enum, auto
from typing import Literal

from channel import (
    Align,
    Block,
    Button,
    Card,
    Click,
    Divider,
    Heading,
    Incoming,
    IncomingText,
    IncomingVoice,
    Paragraph,
    Sent,
    Table,
    TelegramChannel,
    Text,
    Tone,
    Voice,
)

_ARABIC_DIGITS = str.maketrans("0123456789,", "٠١٢٣٤٥٦٧٨٩٬")


@dataclass(frozen=True)
class Product:
    name: str
    quantity: int
    price: int


@dataclass(frozen=True)
class Account:
    customer: str
    products: tuple[Product, ...]
    payments: tuple[int, ...]

    @property
    def total(self) -> int:
        return sum(product.quantity * product.price for product in self.products)

    @property
    def paid(self) -> int:
        return sum(self.payments)


ACCOUNT = Account(
    customer="عميل تجريبي",
    products=(
        Product("فرن متر", 1, 7500),
        Product("فرن ٦٠ × ٧٠", 1, 4500),
        Product("شواية", 1, 6000),
    ),
    payments=(10000, 2000),
)
CORRECTED_ACCOUNT = replace(ACCOUNT, payments=(10000, 3000))

Outcome = Literal["review", "corrected", "confirmed", "cancelled"]
_OUTCOME_NOTE = {
    "corrected": "✏️ تم التصحيح: راجع البطاقة الجديدة بالأسفل.",
    "confirmed": "✅ تم التأكيد. تجربة فقط: لم يُحفظ شيء.",
    "cancelled": "❌ تم الإلغاء. تجربة فقط: لم يُحفظ شيء.",
}
_ORDINALS = ("الأولى", "الثانية", "الثالثة", "الرابعة")
_REVIEW_BUTTONS = (
    (
        Button("▶️ تشغيل", "play", Tone.PRIMARY),
        Button("✅ تأكيد", "confirm", Tone.POSITIVE),
    ),
    (
        Button("🎙️ تصحيح", "correct"),
        Button("❌ إلغاء", "cancel", Tone.NEGATIVE),
    ),
)
_CANCEL_QUESTION = Text(
    "هل أنت متأكد من الإلغاء؟",
    ((Button("نعم، إلغاء", "cancel:yes", Tone.NEGATIVE), Button("لا", "cancel:no")),),
)
_ASK_CORRECTION = "🎙️ أرسل التصحيح برسالة صوتية أو نصية."
_ANSWER_FIRST = "أجب على سؤال الإلغاء أولاً."
_START_HINT = "🎙️ تكلم أو اكتب لتسجيل عميل جديد."


def egp(amount: int) -> str:
    return _arabic(amount) + " ج.م"


def account_card(account: Account, outcome: Outcome = "review") -> Card:
    products = Table(
        header=("المنتج", "الكمية", "السعر"),
        rows=tuple(
            (product.name, _arabic(product.quantity), egp(product.price))
            for product in account.products
        ),
        align=(Align.START, Align.CENTER, Align.END),
    )
    payments = Table(
        header=("الدفعة", "المبلغ"),
        rows=tuple(
            (f"الدفعة {_ORDINALS[index]}", egp(amount))
            for index, amount in enumerate(account.payments)
        ),
        align=(Align.START, Align.END),
    )
    totals = Table(
        header=("الحساب", "المبلغ"),
        rows=(
            ("الإجمالي", egp(account.total)),
            ("المدفوع", egp(account.paid)),
            ("المتبقي", egp(account.total - account.paid)),
        ),
        align=(Align.START, Align.END),
    )
    blocks: tuple[Block, ...] = (
        Heading(f"👤 {account.customer}"),
        products,
        payments,
        totals,
    )
    if outcome != "review":
        blocks += (Divider(), Paragraph(_OUTCOME_NOTE[outcome], strong=True))
        return Card(blocks, right_to_left=True)
    return Card(blocks, _REVIEW_BUTTONS, right_to_left=True)


class _Stage(Enum):
    WAITING_FOR_ENTRY = auto()
    REVIEWING = auto()
    CONFIRMING_CANCEL = auto()


class SajellyReview:
    """Scripted reviews with one user, one entry after another."""

    def __init__(
        self,
        channel: TelegramChannel,
        chat_id: int,
        summary: bytes,
        correction: bytes,
    ) -> None:
        self._channel = channel
        self._chat_id = chat_id
        self._summary = summary
        self._correction = correction
        self._stage = _Stage.WAITING_FOR_ENTRY
        self._account = ACCOUNT
        self._audio = summary
        self._card: Sent | None = None
        self._question: Sent | None = None

    def handle(self, incoming: Incoming) -> None:
        """React to one message or click from the user."""
        match incoming:
            case Click():
                self._on_click(incoming)
            case IncomingText(text=text) if text.startswith("/"):
                self._say(_START_HINT)
            case IncomingText() | IncomingVoice():
                if self._stage is _Stage.WAITING_FOR_ENTRY:
                    self._present(ACCOUNT, self._summary)
                else:
                    self._correct()

    def _on_click(self, click: Click) -> None:
        action = click.action
        answering = action.startswith("cancel:")
        if self._stage is _Stage.CONFIRMING_CANCEL and not answering:
            self._channel.acknowledge(click, _ANSWER_FIRST)
            return
        self._channel.acknowledge(click)
        if self._stage is _Stage.WAITING_FOR_ENTRY:
            return  # A button on a finished card.
        match action:
            case "play":
                self._channel.send(self._chat_id, Voice(self._audio))
            case "confirm":
                self._finish("confirmed")
            case "correct":
                self._say(_ASK_CORRECTION)
            case "cancel":
                self._question = self._channel.send(self._chat_id, _CANCEL_QUESTION)
                self._stage = _Stage.CONFIRMING_CANCEL
            case "cancel:yes":
                self._answer_question("❌ تم الإلغاء.")
                self._finish("cancelled")
            case "cancel:no":
                self._answer_question("👍 نكمل المراجعة.")
                self._stage = _Stage.REVIEWING

    def _present(self, account: Account, audio: bytes) -> None:
        self._account = account
        self._audio = audio
        self._channel.send(self._chat_id, Voice(audio))
        self._card = self._channel.send(self._chat_id, account_card(account))
        self._stage = _Stage.REVIEWING

    def _correct(self) -> None:
        # Scripted: any correction yields the same corrected account.
        if self._stage is _Stage.CONFIRMING_CANCEL:
            self._answer_question("👍 نكمل المراجعة.")
        self._close_card("corrected")
        self._present(CORRECTED_ACCOUNT, self._correction)

    def _finish(self, outcome: Outcome) -> None:
        self._close_card(outcome)
        self._stage = _Stage.WAITING_FOR_ENTRY

    def _close_card(self, outcome: Outcome) -> None:
        if self._card:
            self._channel.replace(self._card, account_card(self._account, outcome))
            self._card = None

    def _answer_question(self, answer: str) -> None:
        if self._question:
            self._channel.replace(self._question, Text(answer))
            self._question = None

    def _say(self, text: str) -> None:
        self._channel.send(self._chat_id, Text(text))


def _arabic(number: int) -> str:
    return f"{number:,}".translate(_ARABIC_DIGITS)
