import httpx
PAYMENT_SERVICE_URL = "http://localhost:8005"


class PaymentClient:

    @staticmethod
    async def pay(order_id, amount):
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{PAYMENT_SERVICE_URL}/payments/",
                json={
                    "order_id": order_id,
                    "amount": amount,
                    "idempotency_key": order_id 
                }
            )

            return response.json()