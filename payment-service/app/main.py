from fastapi import FastAPI
from app.api.payment_router import router as payment_router
from app.db.session import init_db

app = FastAPI(title="Payment Service")

app.include_router(payment_router)

@app.on_event("startup")
async def on_startup():
    await init_db()