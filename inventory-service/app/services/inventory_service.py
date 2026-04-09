from sqlalchemy import select, update
from app.db.session import AsyncSession
from app.db.models.inventory import Inventory


class InventoryService:

    @staticmethod
    async def reserve_stock(db: AsyncSession, product_id: str, quantity: int):
        
        print(f'-----------{product_id}----------{quantity}')

        result = await db.execute(
            update(Inventory)
            .where(
                Inventory.product_id == product_id,
                Inventory.available_stock >= quantity
            )
            .values(available_stock=Inventory.available_stock - quantity)
            .execution_options(synchronize_session="fetch")
        )
        
        print(result.first())

        if result.rowcount == 0:
            raise Exception("Insufficient stock or product not found")

        await db.commit()
        
    @staticmethod
    async def add_stock(db: AsyncSession, product_id: str, quantity: int):
        stmt = (
                select(Inventory)
                .where(Inventory.product_id==product_id)
            )
        
        product = (await db.execute(stmt)).first()
        
        if product:
            stmt = update(Inventory).where(Inventory.product_id==product_id).values(
                available_stock = quantity
            )
            
            await db.execute(stmt)
            await db.commit()
            
            return {
                "message" : "product Updated succesfully"
            }
        
        product = Inventory(
            product_id = product_id,
            available_stock = quantity
        )
        
        db.add(product)
        await db.commit()
    
        return {
            "message" : "product Added succesfully"
        }
        
    @staticmethod
    async def release_stock(db: AsyncSession, product_id: str, quantity: int):

        result = await db.execute(
            update(Inventory)
            .where(Inventory.product_id == product_id)
            .values(
                available_stock=Inventory.available_stock + quantity
            )
        )

        if result.rowcount == 0:
            raise Exception("Product not found")

        await db.commit()

        return {
            "message": "Stock released successfully"
        }