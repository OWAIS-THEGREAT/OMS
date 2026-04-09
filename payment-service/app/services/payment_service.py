from sqlalchemy import select
from app.db.models.payment import Payment
from app.db.enums.payment_status import PaymentStatus


class PaymentService:

    @staticmethod
    async def process_payment(db, data):

        # Step 1: Check idempotency'
        print('-'*70)
        print("hello world1")
        print('-'*70)
        
        result = await db.execute(
            select(Payment).where(
                Payment.idempotency_key == data.idempotency_key
            )
        )
        existing = result.scalar_one_or_none()

        if existing:
            return existing

        status = PaymentStatus.SUCCESS

        payment = Payment(
            order_id=data.order_id,
            amount=data.amount,
            status=status,
            idempotency_key=data.idempotency_key
        )

        db.add(payment)
        await db.commit()
        await db.refresh(payment)

        return payment