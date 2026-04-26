from fastapi import FastAPI
from app.api.order_router import router as order_router
from app.db.session import init_db
from app.core.rabbitmq import RabbitMQ
from app.services.order_consumer import (
    handle_payment_success,
    handle_payment_failed
)
import asyncio

app = FastAPI(title="Order Service")

app.include_router(order_router)

@app.on_event("startup")
async def on_startup():
    await init_db()
    await RabbitMQ.connect()
    
    asyncio.create_task(
        RabbitMQ.consume("payment_success", handle_payment_success)
    )

    asyncio.create_task(
        RabbitMQ.consume("payment_failed", handle_payment_failed)
    )
    