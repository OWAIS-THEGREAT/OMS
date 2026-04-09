from datetime import datetime
from sqlalchemy import DateTime, String, Float, Enum as SqlEnum, func
from sqlalchemy.orm import Mapped, mapped_column
import uuid

from app.db.base import Base
from app.db.enums.order_status import OrderStatus


class Order(Base):
    __tablename__ = "orders"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    user_id: Mapped[str] = mapped_column(String, index=True)

    status: Mapped[OrderStatus] = mapped_column(
        SqlEnum(OrderStatus),
        default=OrderStatus.CREATED
    )

    total_amount: Mapped[float] = mapped_column(Float)
    
    created_at : Mapped[datetime] = mapped_column(DateTime(timezone=False),server_default=func.now(),nullable=False)
    updated_at : Mapped[datetime] = mapped_column(DateTime(timezone=False),server_default=func.now(),onupdate=func.now(),nullable=False)