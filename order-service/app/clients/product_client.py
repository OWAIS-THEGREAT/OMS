import httpx

PRODUCT_SERVICE_URL = "http://localhost:8002" 


class ProductClient:

    @staticmethod
    async def get_product(product_id: str):
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{PRODUCT_SERVICE_URL}/products/{product_id}",
                timeout=5.0
            )

            if response.status_code != 200:
                return None

            return response.json()