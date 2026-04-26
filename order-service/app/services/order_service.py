from app.clients.product_client import ProductClient
from app.clients.inventory_client import InventoryClient
from app.db.models.order import Order
from app.db.models.order_item import OrderItem
from app.db.enums.order_status import OrderStatus
from app.clients.payment_client import PaymentClient
import json
from app.core.rabbitmq import RabbitMQ


class OrderService:

    @staticmethod
    async def create_order(db, user_id, order_data):
        try:
            total = 0
            order_items = []

            # Step 1: Validate + calculate
            for item in order_data.items:
                product = await ProductClient.get_product(item.product_id)

                if not product:
                    raise Exception(f"Product {item.product_id} not found")

                price = product["price"]
                total += item.quantity * price

                order_items.append({
                    "product_id": item.product_id,
                    "quantity": item.quantity,
                    "price": price
                })

            # Step 3: Create order
            order = Order(
                user_id=user_id,
                total_amount=total,
                status=OrderStatus.CREATED
            )

            db.add(order)
            await db.flush()

            db_items = []
            for item in order_items:
                db_items.append(
                    OrderItem(
                        order_id=order.id,
                        product_id=item["product_id"],
                        quantity=item["quantity"],
                        price_at_time=item["price"]
                    )
                )

            db.add_all(db_items)
            await db.commit()
            
            event = {
                "order_id": order.id,
                "user_id": user_id,
                "items": order_items
            }

            await RabbitMQ.publish(
                "order_created",
                json.dumps(event)
            )

            return order
        except Exception as e:
            raise e