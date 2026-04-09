from fastapi import FastAPI
from app.api.order_router import router as order_router
from app.db.session import init_db

app = FastAPI(title="Order Service")

app.include_router(order_router)

@app.on_event("startup")
async def on_startup():
    await init_db()