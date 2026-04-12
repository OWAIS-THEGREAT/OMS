from fastapi import APIRouter, Depends
import httpx

from app.core.config import ORDER_SERVICE
from app.core.dependencies import get_current_user_id

router = APIRouter()


@router.post("/orders")
async def create_order(
    data: dict,
    user_id: str = Depends(get_current_user_id)
):
    async with httpx.AsyncClient() as client:
        response = await client.post(
            f"{ORDER_SERVICE}/orders",
            json=data,
            headers={"user-id": user_id}
        )
        return response.json()