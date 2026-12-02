"""What the speech-entry endpoints receive and send."""

from typing import Literal
from uuid import UUID

from pydantic import BaseModel, Field

# The languages and currencies Sajelly supports. To support another, add it here.
Language = Literal["ar-EG"]
Currency = Literal["EGP"]

# The language failures are explained in when a request names no supported one.
DEFAULT_LANGUAGE: Language = "ar-EG"


class StartDraftRequest(BaseModel):
    """The form fields that come with a draft's first recording.

    Attributes:
        language: The language the recording is spoken in, as a BCP 47 tag.
        currency: The currency of the draft's amounts, as an ISO 4217 code; it
            stays the same for the whole draft.
        request_id: An id the client generates, to cancel the request by.
    """

    language: Language
    currency: Currency
    request_id: UUID


class CorrectDraftRequest(BaseModel):
    """The form fields that come with a spoken correction.

    Attributes:
        revision: The draft's revision the user is looking at; it must be the
            draft's latest revision.
        language: The language the correction is spoken in; it can differ from
            the draft's earlier recordings.
        request_id: An id the client generates, to cancel the request by.
    """

    revision: int = Field(ge=1)
    language: Language
    request_id: UUID


class DraftView(BaseModel):
    """A draft revision as the client sees it, in whole currency units.

    Attributes:
        id: The draft's identity.
        revision: The revision shown.
        customer_name: The customer's name, or None if not given.
        products: The products as spoken; empty if none were given.
        total: The sale's total, or None if not given.
        paid: The amount paid so far, or None if not given.
        remaining: The balance still owed, calculated by the backend, or None.
        language: The language of the draft's latest recording.
        currency: The currency of its amounts, given when the draft started.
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


class DraftResponse(BaseModel):
    """The answer to starting or correcting a draft.

    Attributes:
        draft: The draft's latest revision.
        summary: The model's reply about the draft, including any question.
    """

    draft: DraftView
    summary: str


class SpeakRequest(BaseModel):
    """Which revision of a draft to speak.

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
