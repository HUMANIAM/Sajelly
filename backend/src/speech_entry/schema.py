"""What the voice-interaction endpoints receive and send.

Requests are validated here. Responses carry the voice interaction's meaning:
the session, its latest turn, and the sale draft that turn's answer holds.
"""

from typing import Literal

from pydantic import BaseModel, Field

# The languages and currencies Sajelly supports. To support another, add it here.
Language = Literal["ar-EG"]
Currency = Literal["EGP"]

# The language failures are explained in when a request names no supported one.
DEFAULT_LANGUAGE: Language = "ar-EG"


class StartDraftRequest(BaseModel):
    """The form fields that come with the session's first recording.

    Attributes:
        language: The language the recording is spoken in, as a BCP 47 tag.
        currency: The currency of the sale's amounts, as an ISO 4217 code; the
            session keeps it.
    """

    language: Language
    currency: Currency


class CorrectionRequest(BaseModel):
    """The form fields that come with a spoken correction.

    Attributes:
        voice_interaction_id: The session the draft belongs to.
        revision: The session's latest revision, as the user last saw it.
        language: The language the correction is spoken in; it can differ from
            the session's earlier recordings.
    """

    voice_interaction_id: str = Field(min_length=1)
    revision: int = Field(ge=1)
    language: Language


class DraftRevisionRequest(BaseModel):
    """A draft revision the user acts on: to cancel its correction, or speak it.

    Attributes:
        voice_interaction_id: The session the draft belongs to.
        revision: The revision the user acts on.
    """

    voice_interaction_id: str = Field(min_length=1)
    revision: int = Field(ge=1)


class CustomerView(BaseModel):
    """The customer as understood so far; a missing detail is None.

    Attributes:
        customer_id: An existing customer, when it is unambiguously resolved.
        first_name: The customer's first name.
        middle_name: The customer's middle name.
        last_name: The customer's last name.
        identifying_note: A note that tells customers with the same name apart.
    """

    customer_id: str | None
    first_name: str | None
    middle_name: str | None
    last_name: str | None
    identifying_note: str | None


class SaleOrderView(BaseModel):
    """The sale as understood so far, in whole currency units.

    Attributes:
        products: The products as spoken; empty if none were given.
        total: The sale's total, or None if not given.
        paid: The amount paid so far, or None if not given.
        remaining: The balance still owed, calculated by the backend, or None.
    """

    products: list[str]
    total: int | None
    paid: int | None
    remaining: int | None


class SaleNoteView(BaseModel):
    """The customer and sale the user described, not yet confirmed.

    Attributes:
        customer: The customer, or None if none was described yet.
        sale_order: The sale, or None if none was described yet.
    """

    customer: CustomerView | None
    sale_order: SaleOrderView | None


class DraftResponse(BaseModel):
    """The session's latest turn: the draft under review and the model's reply.

    Attributes:
        voice_interaction_id: The session.
        revision: The session's latest revision, which this turn made.
        language: The language of this turn's recording.
        currency: The session's currency.
        draft: The draft the model understands, or None if it has none yet.
        reply: What the model said; it can ask about a detail still unclear.
    """

    voice_interaction_id: str
    revision: int
    language: Language
    currency: Currency
    draft: SaleNoteView | None
    reply: str


class FailureResponse(BaseModel):
    """A failure, for the client to act on and to explain to the user.

    Attributes:
        error: What failed, as a stable code the client maps to its own words.
        detail: The failure explained to the user, in the language the request
            accepts (Accept-Language), or in DEFAULT_LANGUAGE.
        context: The values the explanation uses, such as a size and its limit.
    """

    error: str
    detail: str
    context: dict[str, int | float] = Field(default_factory=dict)
