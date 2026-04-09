from app.repository.product_repo import ProductRepository

class ProductService:

    @staticmethod
    async def create_product(db, product_data):
        return await ProductRepository.create(db, product_data)

    @staticmethod
    async def get_products(db):
        return await ProductRepository.get_all(db)

    @staticmethod
    async def get_product(db, product_id):
        return await ProductRepository.get_by_id(db, product_id)