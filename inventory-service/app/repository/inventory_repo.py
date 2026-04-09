from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.models.inventory import Inventory


class InventoryRepository:

    @staticmethod
    async def get_by_product(db: AsyncSession, product_id: str):
        result = await db.execute(
            select(Inventory).where(Inventory.product_id == product_id)
        )
        return result.scalar_one_or_none()