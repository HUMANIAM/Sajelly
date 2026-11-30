"""What the speech-entry endpoints receive and send."""

from typing import Literal

from pydantic import BaseModel, Field


class ProposalView(BaseModel):
    """A proposal revision as the client sees it, in whole Egyptian pounds.

    Attributes:
        id: The proposal's identity.
        revision: The revision shown.
        customer_name: The customer's name, or None if not given.
        products: The products as spoken; empty if none were given.
        total: The sale's total, or None if not given.
        paid: The amount paid so far, or None if not given.
        remaining: The balance still owed, calculated by the backend, or None.
        currency: Always "EGP".
    """

    id: str
    revision: int
    customer_name: str | None
    products: list[str]
    total: int | None
    paid: int | None
    remaining: int | None
    currency: Literal["EGP"] = "EGP"


class ProposalResponse(BaseModel):
    """The answer to creating or correcting a proposal.

    Attributes:
        proposal: The proposal's current revision.
        summary: What the model said: a summary of the note, or a question.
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
    """A failure explained to the user.

    Attributes:
        detail: What went wrong and what to do next, in Egyptian Arabic.
    """

    detail: str
