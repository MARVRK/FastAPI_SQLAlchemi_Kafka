from fastapi import APIRouter
from order.dependencies.core import OrderServiceDep, UserIdDep
from order.schemas.responses import OrderResponse
from order.schemas.requests import ChangeOrderStatusRequest
from uuid import UUID

router = APIRouter(prefix="/orders")

@router.get("/healthcheck")
async def check_health_order():
    return {"order_health": "Status OK"}

@router.get("", response_model=list[OrderResponse])
async def fetch_orders(service: OrderServiceDep, user_id: UserIdDep):
    return await service.get_orders(user_id=user_id)

@router.post("", response_model=OrderResponse, status_code=201)
async def create_an_order(service: OrderServiceDep, user_id: UserIdDep):
    return await service.create_order(user_id=user_id)

@router.get("/{order_number}", response_model=OrderResponse)
async def get_order(order_number: UUID, service: OrderServiceDep, user_id: UserIdDep):
    return await service.get_one_order(order_number=order_number, user_id=user_id)

@router.patch("/{order_number}", response_model=OrderResponse)
async def cancel_an_order(order_number: UUID, body: ChangeOrderStatusRequest, user_id: UserIdDep,
                          service: OrderServiceDep):
    return await service.cancel_order(user_id=user_id, order_number=order_number)
