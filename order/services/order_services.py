from sqlalchemy.ext.asyncio import AsyncSession
from order.repositories.order_repo import OrderAbstraction
from order.clients.cart_client import CartClient
from order.clients.product_client import ProductClient


class OrderService:
    def __init__(self,repo :OrderAbstraction,
                 db : AsyncSession,
                 cart_client: CartClient,
                 product_client: ProductClient):
        self.repo = repo
        self.db = db
        self.cart_client = cart_client
        self.product_client = product_client
