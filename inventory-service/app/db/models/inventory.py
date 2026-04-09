from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
import uuid

from app.db.base import Base


class Inventory(Base):
    __tablename__ = "inventory"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )

    product_id: Mapped[str] = mapped_column(String, unique=True, index=True)
    available_stock: Mapped[int] = mapped_column(Integer)