from app.clients.product_client import ProductClient
from app.clients.inventory_client import InventoryClient
from app.db.models.order import Order
from app.db.models.order_item import OrderItem
from app.db.enums.order_status import OrderStatus
from app.clients.payment_client import PaymentClient


class OrderService:

    @staticmethod
    async def create_order(db, user_id, order_data):
        try:
            total = 0
            order_items = []

            # Step 1: Validate + calculate
            print('-'*70)
            print("hello world1")
            print('-'*70)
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
            
            print('-'*70)
            print("hello world2")
            print('-'*70)

            # Step 2: Reserve inventory
            reserved_items = []
            for item in order_items:
                success = await InventoryClient.reserve(
                    item["product_id"],
                    item["quantity"]
                )
                
                if not success:
                    # rollback previous reservations
                    for r in reserved_items:
                        await InventoryClient.release(
                            r["product_id"],
                            r["quantity"]
                        )
                    raise Exception("Inventory reservation failed")

                reserved_items.append(item)
            
            print('-'*70)
            print("hello world3")
            print('-'*70)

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
            
            
            print('-'*70)
            print("hello world4")
            print('-'*70)

            payment = await PaymentClient.pay(order.id, order.total_amount)
            
            print('-'*70)
            print("hello world5")
            print('-'*70)

            if payment["status"] != "success":
                raise Exception("Payment failed")

            order.status = OrderStatus.PAID


            db.add_all(db_items)
            await db.commit()

            return order
        except Exception as e:
            for item in reserved_items:
                await InventoryClient.release(
                    item["product_id"],
                    item["quantity"]
                )

            order.status = OrderStatus.FAILED
            raise e