from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    description: str
    price: float
    category: str

class ProductResponse(ProductCreate):
    id: str

    class Config:
        from_attributes = True