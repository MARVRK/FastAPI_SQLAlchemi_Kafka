from decimal import Decimal
from enum import Enum
from abc import ABC,abstractmethod
from order.error.error import ProductUnavailable

class ProductScenario(Enum):
    NORMAL= "normal"
    MISSING= "missing"
    UNAVAILABLE = "unavailable"

class ProductClient(ABC):
    @abstractmethod
    async def get_prices(self, product_ids: list[int] ) -> dict [int, Decimal]:
        pass

FAKE_PRICES = {1: Decimal("20.5"), 2: Decimal("13.4"), 5: Decimal("19.0")}

class StubProductClient(ProductClient):
    def __init__(self, scenario :ProductScenario = ProductScenario.NORMAL):
        self.scenario = scenario
    async def get_prices(self, product_ids: list[int]) -> dict [int, Decimal]:
        if self.scenario == ProductScenario.UNAVAILABLE:
            raise ProductUnavailable()
        filtered_prices = {product_id: price for (product_id, price) in FAKE_PRICES.items() if product_id in product_ids}

        if self.scenario == ProductScenario.MISSING and product_ids:
            filtered_prices.pop(product_ids[0], None)
        return filtered_prices
