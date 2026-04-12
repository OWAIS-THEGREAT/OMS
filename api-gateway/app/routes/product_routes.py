from fastapi import APIRouter
import httpx

from app.core.config import PRODUCT_SERVICE

router = APIRouter()


@router.get("/products")
async def get_products():
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{PRODUCT_SERVICE}/products")
        return response.json()

@router.get("/products/{product_id}")
async def get_product(product_id: str):
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{PRODUCT_SERVICE}/products/{product_id}"
        )
        return response.json()