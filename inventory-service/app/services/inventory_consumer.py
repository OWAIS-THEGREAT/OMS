import json

from app.services.inventory_service import InventoryService
from app.db.session import AsyncSessionLocal
from app.core.rabbitmq import RabbitMQ


async def handle_order_created(event):
    print("Received order_created event:", event)

    async with AsyncSessionLocal() as db:
        try:
            
            if isinstance(event, str):
                event = json.loads(event)
            
            for item in event["items"]:
                await InventoryService.reserve_stock(
                    db,
                    item["product_id"],
                    item["quantity"]
                )

            await RabbitMQ.publish(
                "inventory_reserved",
                {
                    "order_id": event["order_id"]
                }
            )

        except Exception as e:
            print("Inventory failed:", str(e))

            # ❌ Failure → publish event
            await RabbitMQ.publish(
                "inventory_failed",
                {
                    "order_id": event["order_id"]
                }
            )

async def handle_release_inventory(event):
    print("Received release_inventory:", event)

    async with AsyncSessionLocal() as db:
        try:
            
            for item in event["items"]:
                await InventoryService.release_stock(
                    db,
                    item["product_id"],
                    item["quantity"]
                )

            print("Inventory successfully restored")

        except Exception as e:
            print("Inventory compensation failed:", str(e))