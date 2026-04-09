from sqlalchemy import String, Float, Enum as SqlEnum
from sqlalchemy.orm import Mapped, mapped_column
import uuid

from app.db.base import Base
from app.db.enums.payment_status import PaymentStatus


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )

    order_id: Mapped[str] = mapped_column(String, index=True)

    status: Mapped[PaymentStatus] = mapped_column(
        SqlEnum(PaymentStatus)
    )

    amount: Mapped[float] = mapped_column(Float)

    idempotency_key: Mapped[str] = mapped_column(
        String, unique=True, index=True
    )