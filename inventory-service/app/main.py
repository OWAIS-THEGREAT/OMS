from fastapi import FastAPI
from app.api.inventory_router import router as inventory_router
from app.db.session import init_db
from app.core.rabbitmq import RabbitMQ
from app.services.inventory_consumer import handle_order_created,handle_release_inventory
import asyncio

app = FastAPI(title="Inventory Service")

app.include_router(inventory_router)

@app.on_event("startup")
async def on_startup():
    await init_db()
    await RabbitMQ.connect()
    asyncio.create_task(
        RabbitMQ.consume("order_created", handle_order_created)
    )
    asyncio.create_task(
        RabbitMQ.consume("release_inventory", handle_release_inventory)
    )