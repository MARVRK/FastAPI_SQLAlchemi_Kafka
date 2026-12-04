from enum import Enum
from abc import ABC,abstractmethod
from order.domain.entities import CartItem
from order.error.error import CartUnavailable

class CartScenario(Enum):
    NORMAL= "normal"
    EMPTY= "empty"
    UNAVAILABLE = "unavailable"
    DELETE_FAILS = "delete_fails"

class CartClient(ABC):
    @abstractmethod
    async def delete_cart(self, user_id: int) -> None:
        pass
    @abstractmethod
    async def get_cart(self, user_id:int) -> tuple[CartItem, ...]:
        pass

FAKE_ITEMS = (CartItem(product_id=1, quantity=4),
              CartItem(product_id=2, quantity=11),
              CartItem(product_id=5, quantity=17))

class StubCartClient(CartClient):
    def __init__(self, scenario :CartScenario = CartScenario.NORMAL):
        self.scenario = scenario
    async def delete_cart(self, user_id: int) -> None:
        if self.scenario in (CartScenario.DELETE_FAILS, CartScenario.UNAVAILABLE):
            raise CartUnavailable()

    async def get_cart(self, user_id:int) -> tuple[CartItem, ...] :
        if self.scenario == CartScenario.UNAVAILABLE:
            raise CartUnavailable()
        if self.scenario == CartScenario.EMPTY:
            return ()
        return FAKE_ITEMS