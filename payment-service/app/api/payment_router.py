from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db
from app.schemas.payment_schema import PaymentRequest
from app.services.payment_service import PaymentService

router = APIRouter(prefix="/payments", tags=["Payments"])


@router.post("/")
async def pay(data: PaymentRequest, db: AsyncSession = Depends(get_db)):
    return await PaymentService.process_payment(db, data)