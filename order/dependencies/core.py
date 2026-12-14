from order.clients.cart_client import StubCartClient, CartScenario, CartClient
from order.clients.product_client import StubProductClient, ProductScenario, ProductClient
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from order.infra.base import get_db
from order.repositories.order_repo import OrderRepository, OrderAbstraction
from order.services.order_services import OrderService

def get_order_service (db: AsyncSession = Depends (get_db)) -> OrderService:
    repo = OrderRepository ()
    cart_client = StubCartClient (scenario=CartScenario.NORMAL)
    product_client = StubProductClient (scenario=ProductScenario.NORMAL)
    return OrderService (repo=repo, db=db, cart_client=cart_client, product_client=product_client)

OrderServiceDep = Annotated[OrderService, Depends (get_order_service)]
