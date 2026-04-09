from fastapi import FastAPI
from app.api.v1.product_routes import router as product_router
from app.db.session import init_db

app = FastAPI(title="Product Service")

app.include_router(product_router)

@app.on_event("startup")
async def on_startup():
    await init_db()