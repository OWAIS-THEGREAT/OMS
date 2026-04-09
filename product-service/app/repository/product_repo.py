from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.db.models.product import Product

class ProductRepository:

    @staticmethod
    async def create(db: AsyncSession, product_data):
        product = Product(**product_data.dict())
        db.add(product)
        await db.commit()
        await db.refresh(product)
        return product

    @staticmethod
    async def get_all(db: AsyncSession):
        result = await db.execute(select(Product))
        return result.scalars().all()

    @staticmethod
    async def get_by_id(db: AsyncSession, product_id: str):
        result = await db.execute(
            select(Product).where(Product.id == product_id)
        )
        return result.scalar_one_or_none()