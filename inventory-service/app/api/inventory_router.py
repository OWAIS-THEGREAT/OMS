from fastapi import APIRouter, Depends
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.inventory_schema import StockCreate
from app.services.inventory_service import InventoryService
from app.db.models.inventory import Inventory

router = APIRouter(prefix="/inventory", tags=["Inventory"])


@router.post("/add")
async def add_stock(data: StockCreate, db: AsyncSession = Depends(get_db)):
    return await InventoryService.add_stock(db,data.product_id,data.quantity)

@router.post("/reserve")
async def reserve_stock(data: StockCreate, db: AsyncSession = Depends(get_db)):
    return await InventoryService.reserve_stock(
        db, data.product_id, data.quantity
    )
    
@router.post("/release")
async def release_stock(data: StockCreate, db: AsyncSession = Depends(get_db)):
    return await InventoryService.release_stock(
        db, data.product_id, data.quantity
    )