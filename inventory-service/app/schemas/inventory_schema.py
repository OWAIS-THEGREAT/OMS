from pydantic import BaseModel


class StockCreate(BaseModel):
    product_id: str
    quantity: int


class StockResponse(BaseModel):
    product_id: str
    available_stock: int

    class Config:
        from_attributes = True