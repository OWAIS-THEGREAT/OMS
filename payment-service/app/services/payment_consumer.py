from app.services.payment_service import PaymentService
from app.db.session import AsyncSessionLocal
from app.core.rabbitmq import RabbitMQ


async def handle_inventory_reserved(event):
    print("Received inventory_reserved:", event)

    async with AsyncSessionLocal() as db:
        try:
            order_id = event["order_id"]

            # 💡 In real system → fetch order amount
            amount = 100  # temp (we improve later)

            payment = await PaymentService.process_payment(
                db,
                type("obj", (), {
                    "order_id": order_id,
                    "amount": amount,
                    "idempotency_key": order_id
                })
            )

            if payment.status.value == "success":
                await RabbitMQ.publish(
                    "payment_success",
                    {"order_id": order_id}
                )
            else:
                await RabbitMQ.publish(
                    "payment_failed",
                    {"order_id": order_id}
                )

        except Exception as e:
            print("Payment failed:", str(e))

            await RabbitMQ.publish(
                "payment_failed",
                {"order_id": event["order_id"]}
            )