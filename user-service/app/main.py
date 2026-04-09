from fastapi import FastAPI
from app.api.v1.auth_router import router as auth_router
from app.api.v1.user_routes import router as user_routes
from app.db.session import init_db

app = FastAPI(title="User Service")

app.include_router(auth_router)
app.include_router(user_routes)

@app.on_event("startup")
async def on_startup():
    await init_db()