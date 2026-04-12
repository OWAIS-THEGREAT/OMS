from fastapi import FastAPI

from app.routes import auth_routes, product_routes, order_routes

app = FastAPI(title="API Gateway")

app.include_router(auth_routes.router)
app.include_router(product_routes.router)
app.include_router(order_routes.router)