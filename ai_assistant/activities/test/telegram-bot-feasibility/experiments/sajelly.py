"""Sajelly's scripted entry review, with fixed synthetic data.

Many users cannot read or write, so the card speaks through icons and the
voice note that follows it. The user speaks or writes an entry; Sajelly
answers with the account card, holding one button, ✅ confirm, and then the
spoken summary. Any later voice or text message is a correction: the old card
closes and the corrected card and its scripted audio follow. Without a
confirmation the entry stays a draft; there is nothing to cancel. After a
confirmation Sajelly says the entry was saved and invites the next one, so a
user entering many customers stays in the loop.

Nothing is understood by a model; only the CLI keeps what the user sends.
"""

from dataclasses import dataclass, replace
from typing import Literal

from channel import (
    Align,
    Button,
    Card,
    Click,
    Heading,
    Incoming,
    IncomingText,
    IncomingVoice,
    Paragraph,
    Row,
    Section,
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
    icon: str
    name: str
    quantity: int
    price: int


@dataclass(frozen=True)
class Account:
    customer: str
    products: tuple[Product, ...]
    payments: tuple[int, ...]
    corrected_payment: int | None = None  # Index of the payment a user changed.

    @property
    def total(self) -> int:
        return sum(product.quantity * product.price for product in self.products)

    @property
    def paid(self) -> int:
        return sum(self.payments)


ACCOUNT = Account(
    customer="عميل تجريبي",
    products=(
        Product("🔥", "فرن متر", 1, 7500),
        Product("🔥", "فرن ٦٠ × ٧٠", 1, 4500),
        Product("🍖", "شواية", 1, 6000),
    ),
    payments=(10000, 2000),
)
CORRECTED_ACCOUNT = replace(ACCOUNT, payments=(10000, 3000), corrected_payment=1)

State = Literal["draft", "corrected", "confirmed"]
_STATUS = {
    "draft": "🟡 مسودة: في انتظار تأكيدك",
    "corrected": "✏️ تم التصحيح: البطاقة الجديدة بالأسفل ⬇️",
    "confirmed": "🟢 تم الحفظ ✅",
}
_HOW_TO_CORRECT = "🎙️ للتصحيح: ابعت رسالة صوتية أو اكتب"
_CONFIRM = ((Button("✅ تأكيد", "confirm", Tone.POSITIVE),),)
_NEW_ENTRY = ((Button("➕ عميل جديد", "new", Tone.PRIMARY),),)
_SAVED = "✅ تم حفظ الحساب 👏\n🎙️ ابعت العميل اللي بعده"
_ASK_NEW = "🎙️ اتكلم أو اكتب العميل الجديد"
_FINISH_FIRST = "أكّد البطاقة المفتوحة أو صحّحها الأول"
_ORDINALS = ("الأولى", "الثانية", "الثالثة", "الرابعة")
_START_HINT = "🎙️ اتكلم أو اكتب لتسجيل عميل جديد."


def egp(amount: int) -> str:
    return _arabic(amount) + " ج.م"


def account_card(account: Account, state: State = "draft") -> Card:
    """One wide table: products, payments and the balance, each line with an icon."""
    rows: list[Row | Section] = [Section("🛒 المنتجات")]
    rows += [
        Row(
            (
                f"{product.icon} {product.name}",
                f"× {_arabic(product.quantity)}",
                egp(product.price),
            )
        )
        for product in account.products
    ]
    rows.append(Section("💵 الدفعات"))
    for index, amount in enumerate(account.payments):
        mark = " ✏️" if index == account.corrected_payment else ""
        label = f"💵 الدفعة {_ORDINALS[index]}{mark}"
        rows.append(Row((label, "", egp(amount)), strong=bool(mark)))
    rows += [
        Section("🧮 الحساب"),
        Row(("🧾 الإجمالي", "", egp(account.total))),
        Row(("✅ المدفوع", "", egp(account.paid))),
        Row(("⏳ الباقي", "", egp(account.total - account.paid)), strong=True),
    ]
    table = Table(
        header=("البيان", "العدد", "المبلغ"),
        rows=tuple(rows),
        align=(Align.START, Align.CENTER, Align.END),
    )
    heading = Heading(f"👤 {account.customer}")
    status = Paragraph(_STATUS[state], strong=True)
    if state == "draft":
        return Card(
            (heading, status, table, Paragraph(_HOW_TO_CORRECT)),
            _CONFIRM,
            right_to_left=True,
        )
    buttons = _NEW_ENTRY if state == "confirmed" else ()
    return Card((heading, status, table), buttons, right_to_left=True)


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
        self._account = ACCOUNT
        self._draft: Sent | None = None  # The card waiting for confirmation.

    def handle(self, incoming: Incoming) -> None:
        """React to one message or click from the user."""
        match incoming:
            case Click(action="confirm") if self._draft:
                self._channel.acknowledge(incoming, "✅ تم الحفظ")
                self._close("confirmed")
                self._channel.send(self._chat_id, Text(_SAVED))
            case Click(action="new") if self._draft:
                self._channel.acknowledge(incoming, _FINISH_FIRST)
            case Click(action="new"):
                self._channel.acknowledge(incoming)
                self._channel.send(self._chat_id, Text(_ASK_NEW))
            case Click():
                self._channel.acknowledge(incoming)  # A button on a closed card.
            case IncomingText(text=text) if text.startswith("/"):
                self._channel.send(self._chat_id, Text(_START_HINT))
            case IncomingText() | IncomingVoice() if self._draft:
                # Scripted: any correction yields the same corrected account.
                self._close("corrected")
                self._present(CORRECTED_ACCOUNT, self._correction)
            case IncomingText() | IncomingVoice():
                self._present(ACCOUNT, self._summary)

    def _present(self, account: Account, audio: bytes) -> None:
        self._account = account
        self._draft = self._channel.send(self._chat_id, account_card(account))
        self._channel.send(self._chat_id, Voice(audio))

    def _close(self, state: State) -> None:
        if self._draft:
            self._channel.replace(self._draft, account_card(self._account, state))
            self._draft = None


def _arabic(number: int) -> str:
    return f"{number:,}".translate(_ARABIC_DIGITS)
