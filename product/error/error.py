class ProductNotFound(Exception):
    code = "PRODUCT_NOT_FOUND"
    def __init__(self):
        self.message = "Product not found"
        super().__init__(self.message)
