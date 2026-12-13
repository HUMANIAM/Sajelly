"""Sajelly's scripted account review, with fixed synthetic data.

Plays Sajelly's side of the review loop: show the account card, play the
summary, accept one correction, then confirm or cancel. Nothing is saved; no
model is called. See the static examples in README.md.
"""

from dataclasses import dataclass, replace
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

CORRECTION = "الدفعة الثانية ٣٠٠٠"
_ARABIC_DIGITS = str.maketrans("0123456789,", "٠١٢٣٤٥٦٧٨٩٬")
_WESTERN_DIGITS = str.maketrans("٠١٢٣٤٥٦٧٨٩", "0123456789")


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

Outcome = Literal["review", "confirmed", "cancelled"]
_OUTCOME_NOTE = {
    "confirmed": "✅ تم التأكيد. تجربة فقط: لم يُحفظ شيء.",
    "cancelled": "❌ تم الإلغاء. تجربة فقط: لم يُحفظ شيء.",
}
_ASK_CORRECTION = f"أرسل التصحيح نصاً أو صوتاً، مثلاً: {CORRECTION}"
_ONLY_ONE_CORRECTION = f"هذه التجربة تفهم تصحيحاً واحداً فقط: {CORRECTION}"
_NO_SUMMARY = "لا يوجد تسجيل للملخص. شغّل خطوة voice أولاً."
_ORDINALS = ("الأولى", "الثانية", "الثالثة", "الرابعة")
_REVIEW_BUTTONS = (
    (Button("▶️ تشغيل الملخص", "sajelly:play", Tone.PRIMARY),),
    (
        Button("✏️ تصحيح", "sajelly:correct"),
        Button("✅ تأكيد", "sajelly:confirm", Tone.POSITIVE),
        Button("❌ إلغاء", "sajelly:cancel", Tone.NEGATIVE),
    ),
)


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


class SajellyReview:
    """One scripted review conversation with one user."""

    def __init__(
        self,
        channel: TelegramChannel,
        chat_id: int,
        summary: bytes | None,
        update: Literal["edit", "new"] = "edit",
    ) -> None:
        self._channel = channel
        self._chat_id = chat_id
        self._summary = summary
        self._update = update
        self._account = ACCOUNT
        self._card: Sent | None = None
        self._awaiting_correction = False

    def start(self) -> None:
        self._card = self._channel.send(self._chat_id, account_card(self._account))

    def handle(self, incoming: Incoming) -> bool:
        """React to one message or click; return True when the review ends."""
        match incoming:
            case Click(action=action):
                self._channel.acknowledge(incoming)
                return self._on_action(action)
            case IncomingText(text=text) if self._awaiting_correction:
                if _normalized(text) == _normalized(CORRECTION):
                    self._apply_correction()
                else:
                    self._say(_ONLY_ONE_CORRECTION)
            case IncomingVoice() if self._awaiting_correction:
                # Scripted: any voice note stands for the fixed correction.
                self._apply_correction()
        return False

    def _on_action(self, action: str) -> bool:
        match action:
            case "sajelly:play":
                if self._summary:
                    summary = Voice(self._summary, "ملخص الحساب")
                    self._channel.send(self._chat_id, summary)
                else:
                    self._say(_NO_SUMMARY)
            case "sajelly:correct":
                self._awaiting_correction = True
                self._say(_ASK_CORRECTION)
            case "sajelly:confirm":
                self._show(account_card(self._account, "confirmed"))
                return True
            case "sajelly:cancel":
                self._show(account_card(self._account, "cancelled"))
                return True
        return False

    def _apply_correction(self) -> None:
        self._awaiting_correction = False
        self._account = CORRECTED_ACCOUNT
        self._show(account_card(self._account))

    def _show(self, card: Card) -> None:
        if self._update == "edit" and self._card:
            self._channel.replace(self._card, card)
        else:
            self._card = self._channel.send(self._chat_id, card)

    def _say(self, text: str) -> None:
        self._channel.send(self._chat_id, Text(text))


def _arabic(number: int) -> str:
    return f"{number:,}".translate(_ARABIC_DIGITS)


def _normalized(text: str) -> str:
    return " ".join(text.translate(_WESTERN_DIGITS).split())
