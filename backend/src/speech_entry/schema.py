"""What the speech-entry endpoints receive and send."""

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field

# The languages and currencies Sajelly supports. The first release supports
# Egyptian Arabic and Egyptian pounds; another one is added here.
Language = Literal["ar-EG"]
Currency = Literal["EGP"]

# The language failures are explained in when a request names no supported one.
DEFAULT_LANGUAGE: Language = "ar-EG"


class CreateProposalRequest(BaseModel):
    """The form fields that come with a new recording.

    Attributes:
        language: The language the recording is spoken in, as a BCP 47 tag.
        currency: The currency of the amounts in it, as an ISO 4217 code.
        request_id: An id the client generates, to cancel the request by.
    """

    language: Language
    currency: Currency
    request_id: UUID


class CorrectProposalRequest(BaseModel):
    """The form fields that come with a spoken correction.

    Attributes:
        base_revision: The revision the user is looking at.
        request_id: An id the client generates, to cancel the request by.
    """

    base_revision: int = Field(ge=1)
    request_id: UUID


class ProposalView(BaseModel):
    """A proposal revision as the client sees it, in whole currency units.

    Attributes:
        id: The proposal's identity.
        revision: The revision shown.
        customer_name: The customer's name, or None if not given.
        products: The products as spoken; empty if none were given.
        total: The sale's total, or None if not given.
        paid: The amount paid so far, or None if not given.
        remaining: The balance still owed, calculated by the backend, or None.
        language: The language the note is spoken in, given when it was created.
        currency: The currency of its amounts, given when it was created.
    """

    id: str
    revision: int
    customer_name: str | None
    products: list[str]
    total: int | None
    paid: int | None
    remaining: int | None
    language: Language
    currency: Currency


class ProposalResponse(BaseModel):
    """The answer to creating or correcting a proposal.

    Attributes:
        proposal: The proposal's current revision.
        summary: The model's reply about the note, including any question.
    """

    proposal: ProposalView
    summary: str


class SpeakRequest(BaseModel):
    """Which revision of a proposal to speak.

    Attributes:
        revision: The revision the user is looking at.
    """

    revision: int = Field(ge=1)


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
