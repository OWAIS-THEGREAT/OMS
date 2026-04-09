from fastapi import FastAPI
from app.api.inventory_router import router as inventory_router
from app.db.session import init_db

app = FastAPI(title="Inventory Service")

app.include_router(inventory_router)

@app.on_event("startup")
async def on_startup():
    await init_db()