"""Sales-domain models shared by form submission and speech entry."""

from uuid import uuid4

from sqlalchemy import JSON, CheckConstraint, Index, func
from sqlmodel import Field, SQLModel


# Confirmed Customer and SaleOrder are database records.
# CustomerDraft and SaleOrderDraft are incomplete, non-table input models.
# A draft must not weaken the requirements of a confirmed business record.


class CustomerDraft(SQLModel):
    """Customer details still being identified or corrected."""

    customer_id: str | None = None  # Existing customer, if unambiguously resolved.
    first_name: str | None = None
    last_name: str | None = None
    middle_name: str | None = None
    identifying_note: str | None = None


class SaleOrderDraft(SQLModel):
    """Sale details still being collected or clarified."""

    products: list[str] = Field(default_factory=list)
    total: int | None = None
    paid: int | None = None
    stated_remaining: int | None = None  # What the user said, not the calculated value.
    currency: str | None = None

    @property
    def remaining(self) -> int | None:
        """The balance still owed, calculated from the draft.

        Returns:
            Total minus paid when both are known and paid does not exceed total;
            None when paid exceeds total; otherwise the remaining the user stated.
        """
        raise NotImplementedError


class Customer(SQLModel, table=True):
    """Confirmed customer; first and last names are mandatory."""

    __tablename__ = "customer"

    id: str = Field(default_factory=lambda: uuid4().hex, primary_key=True)
    first_name: str
    last_name: str
    middle_name: str | None = None
    identifying_note: str | None = None

    __table_args__ = (
        CheckConstraint("length(trim(first_name)) >= 2", name="ck_customer_first_name"),
        CheckConstraint("length(trim(last_name)) >= 2", name="ck_customer_last_name"),
    )


# COALESCE makes absent optional fields equal for customer uniqueness.
# A plain UNIQUE(first_name, middle_name, last_name, identifying_note)
# would permit duplicates when nullable fields are NULL.
Index(
    "uq_customer_identity",
    Customer.first_name,
    Customer.last_name,
    func.coalesce(Customer.middle_name, ""),
    func.coalesce(Customer.identifying_note, ""),
    unique=True,
)


class SaleOrder(SQLModel, table=True):
    """Confirmed sale associated with an unambiguously identified customer."""

    __tablename__ = "sale_order"

    id: str = Field(default_factory=lambda: uuid4().hex, primary_key=True)
    customer_id: str = Field(foreign_key="customer.id", index=True)
    products: list[str] = Field(sa_type=JSON)
    total: int
    paid: int
    currency: str

    __table_args__ = (
        CheckConstraint(
            "total > 0 AND total <= 100000 AND paid > 0 AND paid <= total",
            name="ck_sale_order_amounts",
        ),
        CheckConstraint("currency = 'EGP'", name="ck_sale_order_currency"),
    )

    @property
    def remaining(self) -> int:
        """Authoritative balance: never stored or independently entered."""
        return self.total - self.paid
