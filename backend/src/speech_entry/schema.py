"""What the voice-interaction endpoints receive and send.

Each request is followed by its response, when it has one. A request that
does not match its model here raises SajellyRequestValidationError. Responses
carry the voice interaction's meaning: the session, its latest turn, and the
sale draft that turn's answer holds.
"""

from collections.abc import Mapping
from dataclasses import dataclass
from typing import ClassVar, Literal, Self

from fastapi import UploadFile
from pydantic import BaseModel, Field, ModelWrapValidatorHandler, model_validator

from src.speech_entry.errors import ContextValue, SajellyError

# The languages and currencies Sajelly supports. To support another, add it here.
Language = Literal["ar-EG"]
Currency = Literal["EGP"]


@dataclass(eq=False)
class SajellyRequestValidationError(SajellyError):
    """The request does not match its model in this module.

    A field is missing, or its type or value is not one the model allows. A
    rule the request breaks beyond its model, such as a recording's limits,
    is the failure of the layer that owns that rule.

    Attributes:
        field: The first field that failed, as the request names it, such as
            "language".
        expected: What the model accepts there, such as "ar-EG", or
            "required" when the field is missing.
    """

    code: ClassVar[str] = "malformed_request"
    messages: ClassVar[Mapping[str, str]] = {
        "ar-EG": (
            "الطلب فيه مشكلة في {field}: المتوقع {expected}. صحّح الطلب وابعته تاني."
        ),
    }
    field: str
    expected: str


class SajellyRequest(BaseModel):
    """A request the voice-interaction endpoints receive.

    Every request model inherits it, so a request its model rejects raises
    SajellyRequestValidationError, not Pydantic's ValidationError.
    """

    @model_validator(mode="wrap")
    @classmethod
    def reject_as_sajelly_error(
        cls, data: object, handler: ModelWrapValidatorHandler[Self]
    ) -> Self:
        """Validate the request against its model.

        Args:
            data: The request's fields, as received.
            handler: Pydantic's validation of the model.

        Returns:
            The validated request.

        Raises:
            SajellyRequestValidationError: For the first field the model
                rejects.
        """
        raise NotImplementedError


class SaleDraftRequest(SajellyRequest):
    """The form that starts a sale draft: the first recording and its context.

    Attributes:
        audio: The voice recording, as WebM.
        language: The language the recording is spoken in, as a BCP 47 tag.
        currency: The currency of the sale's amounts, as an ISO 4217 code.
    """

    audio: UploadFile
    language: Language
    currency: Currency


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


class SaleDraftResponse(BaseModel):
    """The session's latest turn: the draft under review and the model's reply.

    Attributes:
        voice_interaction_id: The session.
        revision: The session's latest revision, which this turn made.
        language: The language of this turn's recording.
        currency: The currency of this turn's amounts.
        draft: The draft the model understands, or None if it has none yet.
        reply: What the model said; it can ask about a detail still unclear.
    """

    voice_interaction_id: str
    revision: int
    language: Language
    currency: Currency
    draft: SaleNoteView | None
    reply: str


class SaleDraftCorrectionRequest(SajellyRequest):
    """The form that corrects the sale draft: a recording and its context.

    The correction always applies to the session's latest draft.

    Attributes:
        voice_interaction_id: The session the draft belongs to.
        audio: The voice recording of the correction, as WebM.
        language: The language the correction is spoken in, as a BCP 47 tag.
        currency: The currency of the amounts in it, as an ISO 4217 code.
    """

    voice_interaction_id: str = Field(min_length=1)
    audio: UploadFile
    language: Language
    currency: Currency


# A correction answers with the corrected draft, in the shape a new draft has.
SaleDraftCorrectionResponse = SaleDraftResponse


class SaleDraftCorrectionCancelRequest(SajellyRequest):
    """Cancels the session's ongoing correction.

    The answer is 204 with no body, so this request has no response model.

    Attributes:
        voice_interaction_id: The session whose correction is cancelled.
    """

    voice_interaction_id: str = Field(min_length=1)


class SaleSpeakRequest(SajellyRequest):
    """A report to speak aloud.

    The answer is the spoken report as audio/mpeg, so this request has no
    response model.

    Attributes:
        report: The text to speak.
    """

    report: str = Field(min_length=1)


class FailureResponse(BaseModel):
    """A failure of any request, for the client to act on and to explain.

    Attributes:
        error: What failed, as a stable code the client maps to its own words.
        detail: The failure explained to the user, in the language the request
            accepts (Accept-Language), or in DEFAULT_LANGUAGE.
        context: The values the explanation uses, such as a size and its
            limit, or the field that failed.
    """

    error: str
    detail: str
    context: dict[str, ContextValue] = Field(default_factory=dict)
