from fastapi import APIRouter, Depends, Header
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.order_schema import OrderCreate
from app.services.order_service import OrderService

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/")
async def create_order(
    order: OrderCreate,
    user_id: str = Header(...),
    db: AsyncSession = Depends(get_db)
):
    return await OrderService.create_order(db, user_id, order)