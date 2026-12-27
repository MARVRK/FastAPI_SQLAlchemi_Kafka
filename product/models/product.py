from decimal import Decimal
from sqlalchemy import String, Integer, DECIMAL, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from product.infra.base import Base

class Product(Base):
	__tablename__ = "product"

	id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
	name: Mapped[str] = mapped_column(String(length=50))
	available_amount: Mapped[int] = mapped_column(Integer,default=0)
	current_price: Mapped[Decimal] = mapped_column(DECIMAL(scale=2,precision=10),nullable=False)
	__table_args__ = (UniqueConstraint("name", name="product_table_unique_name"),)