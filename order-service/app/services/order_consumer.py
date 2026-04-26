from app.db.session import AsyncSessionLocal
from app.db.models.order import Order
from app.db.models.order_item import OrderItem
from app.db.enums.order_status import OrderStatus
from app.core.rabbitmq import RabbitMQ
from sqlalchemy import select


# ✅ Payment Success
async def handle_payment_success(event):
    print("Received payment_success:", event)

    async with AsyncSessionLocal() as db:
        order_id = event["order_id"]

        result = await db.execute(
            select(Order).where(Order.id == order_id)
        )
        order = result.scalar_one_or_none()

        if not order:
            print("Order not found")
            return

        order.status = OrderStatus.PAID
        await db.commit()

        print(f"Order {order_id} marked as PAID")


# ❌ Payment Failed
async def handle_payment_failed(event):
    print("Received payment_failed:", event)

    async with AsyncSessionLocal() as db:
        order_id = event["order_id"]

        result = await db.execute(
            select(Order).where(Order.id == order_id)
        )
        order = result.scalar_one_or_none()

        if not order:
            print("Order not found")
            return

        order.status = OrderStatus.FAILED
        await db.commit()

        print(f"Order {order_id} marked as FAILED")
        
        items_result = await db.execute(
            select(OrderItem).where(OrderItem.order_id == order_id)
        )
        order_items = items_result.scalars().all()

        # 🔥 Compensation → release inventory
        await RabbitMQ.publish(
            "release_inventory",
            {
                "order_id": order_id,
                "items": [
                    {
                        "product_id": item.product_id,
                        "quantity": item.quantity
                    }
                    for item in order_items   # make sure relationship exists
                ]
            }
        )