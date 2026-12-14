class ServiceUnavailable(Exception):
    code = "SERVICE_UNAVAILABLE"
    def __init__(self, service):
        self.service = service
        self.message = f"{self.service} service unavailable"
        super().__init__(self.message)

class CartUnavailable(ServiceUnavailable):
    def __init__(self):
        super().__init__(service="cart")


class ProductUnavailable(ServiceUnavailable):
    def __init__(self):
        super().__init__(service="product")


class CartEmpty(Exception):
    code = "CART_EMPTY"
    def __init__(self):
        self.message = "Cannot place an order: cart is empty"
        super().__init__(self.message)

class ProductNotFound(Exception):
    code = "PRODUCT_NOT_FOUND"
    def __init__(self, missing_products: list[int]):
        self.missing_products = missing_products
        self.message = "Some products from the cart are no longer available"
        super().__init__(self.message)

class OrderNotFound(Exception):
    code = "ORDER_NOT_FOUND"
    def __init__(self):
        self.message = "Order not found"
        super().__init__(self.message)



