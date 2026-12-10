# The cart page: one line for each product in the cart.


class CartPage:
    def __init__(self, page):
        self.page = page
        self.line_price = page.locator('[data-test="line-price"]')
