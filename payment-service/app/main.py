from fastapi import FastAPI
from app.api.payment_router import router as payment_router
from app.db.session import init_db
from app.core.rabbitmq import RabbitMQ
from app.services.payment_consumer import handle_inventory_reserved
import asyncio

app = FastAPI(title="Payment Service")

app.include_router(payment_router)

@app.on_event("startup")
async def on_startup():
    await init_db()
    await RabbitMQ.connect()

    asyncio.create_task(
        RabbitMQ.consume("inventory_reserved", handle_inventory_reserved)
    )