from fastapi import APIRouter
import httpx

from app.core.config import USER_SERVICE

router = APIRouter()


@router.post("/auth/signup")
async def signup(data: dict):
    async with httpx.AsyncClient() as client:
        res = await client.post(f"{USER_SERVICE}/auth/signup", json=data)
        return res.json()


@router.post("/auth/login")
async def login(data: dict):
    async with httpx.AsyncClient() as client:
        res = await client.post(f"{USER_SERVICE}/auth/login", json=data)
        return res.json()