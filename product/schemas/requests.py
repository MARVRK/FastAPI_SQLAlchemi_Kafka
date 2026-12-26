from typing import Annotated
from decimal import Decimal
from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)]
    available_amount: Annotated[int, Field(ge=0)] = 0
    current_price: Annotated[Decimal, Field(gt=0, max_digits=10, decimal_places=2)]

class ProductUpdate(BaseModel):
    name: Annotated[str, Field(min_length=3, max_length=50)]
    available_amount: Annotated[int, Field(ge=0)] | None = None
    current_price: Annotated[Decimal, Field(gt=0, max_digits=10, decimal_places=2)] | None = None
