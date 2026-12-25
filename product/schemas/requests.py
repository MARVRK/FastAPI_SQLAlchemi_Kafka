from typing import Annotated

from pydantic import BaseModel, Field

class ProductCreate(BaseModel):
    product: Annotated[str, Field(min_length=3, max_length=50)]
    available_amount: int = 0

class ProductUpdate(BaseModel):
    product: Annotated[str, Field(min_length=3, max_length=50)]
    available_amount: int | None = None
