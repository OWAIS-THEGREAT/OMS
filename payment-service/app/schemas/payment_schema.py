from pydantic import BaseModel


class PaymentRequest(BaseModel):
    order_id: str
    amount: float
    idempotency_key: str


class PaymentResponse(BaseModel):
    status: str