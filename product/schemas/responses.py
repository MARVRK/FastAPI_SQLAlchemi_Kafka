from pydantic import BaseModel, ConfigDict, Field
from decimal import Decimal


class ProductResponse(BaseModel):
    id: int
    name: str
    available_amount: int
    current_price: Decimal

    model_config = ConfigDict(from_attributes=True)
