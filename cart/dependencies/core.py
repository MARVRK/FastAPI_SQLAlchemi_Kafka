from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, Header
from cart.infra.base import get_db
from cart.services.cart_service import CartService
from cart.repositories.cart_repo import CartRepository

def get_cart_service (db: AsyncSession = Depends (get_db)) -> CartService:
    cart_repo = CartRepository ()
    return CartService (repo=cart_repo, db=db)

def get_userid_from_header(x_user_id: Annotated[int, Header(gt=0)]) -> int:
    return x_user_id

CartServiceDep = Annotated[CartService, Depends (get_cart_service)]
UserIdDep = Annotated[int, Depends(get_userid_from_header)]
