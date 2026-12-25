from uuid import uuid4, UUID
from sqlalchemy.ext.asyncio import AsyncSession
from order.repositories.order_repo import OrderAbstraction
from order.clients.cart_client import CartClient
from order.clients.product_client import ProductClient
from order.domain.entities import PlacedOrder, ProductsFromOrder
from order.error.error import CartEmpty, ProductNotFound, CartUnavailable, OrderNotFound
from order.domain.enums import OrderStatus
from loguru import logger

class OrderService:
    def __init__(self, repo: OrderAbstraction, db: AsyncSession, cart_client: CartClient, product_client: ProductClient):
        self.repo = repo
        self.db = db
        self.cart_client = cart_client
        self.product_client = product_client

    async def create_order(self, user_id: int) -> PlacedOrder:
        cart_products = await self.cart_client.get_cart(user_id=user_id)
        if not cart_products:
            raise CartEmpty()

        fetched_ids_from_cart = [cart.product_id for cart in cart_products]

        prices_of_products = await self.product_client.get_prices(product_ids=fetched_ids_from_cart)
        missing_ids = set(fetched_ids_from_cart) - prices_of_products.keys()

        if missing_ids:
            raise ProductNotFound(missing_products=sorted(missing_ids))

        placed_order = PlacedOrder(order_number=uuid4(), status=OrderStatus.CREATED, order_items=tuple(
            ProductsFromOrder(product_id=p.product_id, quantity=p.quantity, price_at_time=prices_of_products[p.product_id]) for p in cart_products))

        await self.repo.create_order(user_id=user_id, new_order=placed_order, db=self.db)
        await self.db.commit()

        try:
            await self.cart_client.delete_cart(user_id=user_id)
        except CartUnavailable:
            logger.warning("Error_with_Cart_Deleting for user:{user_id} order_number:{order_number}", user_id=user_id,
                           order_number=placed_order.order_number)
        return placed_order

    async def get_one_order(self, user_id: int, order_number: UUID) -> PlacedOrder:
        fetched_order = await self.repo.get_one_order(db=self.db, user_id=user_id, order_number=order_number)
        if fetched_order is None:
            raise OrderNotFound()
        return fetched_order

    async def get_orders(self, user_id: int) -> list[PlacedOrder]:
        return await self.repo.get_orders(db=self.db, user_id=user_id)

    async def cancel_order(self, user_id: int, order_number: UUID) -> PlacedOrder:
        canceled_order = await self.repo.cancel_order(db=self.db, user_id=user_id, order_number=order_number)
        if canceled_order is None:
            return await self.get_one_order(user_id=user_id, order_number=order_number)
        await self.db.commit()
        return canceled_order
