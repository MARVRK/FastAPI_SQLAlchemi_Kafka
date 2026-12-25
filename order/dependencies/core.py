from order.clients.cart_client import StubCartClient, CartScenario, CartClient
from order.clients.product_client import StubProductClient, ProductScenario, ProductClient
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, Header
from order.infra.base import get_db
from order.repositories.order_repo import OrderRepository, OrderAbstraction
from order.services.order_services import OrderService

def get_order_service(db: AsyncSession = Depends(get_db)) -> OrderService:
    repo = OrderRepository()
    cart_client = StubCartClient(scenario=CartScenario.NORMAL)
    product_client = StubProductClient(scenario=ProductScenario.NORMAL)
    return OrderService(repo=repo, db=db, cart_client=cart_client, product_client=product_client)

def get_userid_from_header(x_user_id: Annotated[int, Header()]) -> int:
    return x_user_id

OrderServiceDep = Annotated[OrderService, Depends(get_order_service)]
UserIdDep = Annotated[int, Depends(get_userid_from_header)]
