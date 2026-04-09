import httpx

INVENTORY_SERVICE_URL = "http://localhost:8002"


class InventoryClient:

    @staticmethod
    async def reserve(product_id: str, quantity: int):
        try:
            async with httpx.AsyncClient() as client:
                response = await client.post(
                    f"{INVENTORY_SERVICE_URL}/inventory/reserve",
                    json={
                        "product_id": product_id,
                        "quantity": quantity
                    },
                    timeout=2.0
                )

                if response.status_code != 200:
                    return False

                return True

        except httpx.RequestError:
            return False
        
        
    @staticmethod
    async def release(product_id: str, quantity: int):
        async with httpx.AsyncClient() as client:
            await client.post(
                f"{INVENTORY_SERVICE_URL}/inventory/release",
                json={
                    "product_id": product_id,
                    "quantity": quantity
                }
            )