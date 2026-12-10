# The page of one product: its name, its price, the quantity box and the add to cart button.
# The cart icon in the header is here too, because that is where the tests look at it.


class ProductDetailsPage:
    def __init__(self, page):
        self.page = page

        # The home page's product list uses the same data-test value, on smaller headings.
        # The h1 is the big heading of this page, so it only matches here.
        self.name = page.locator('h1[data-test="product-name"]')
        self.unit_price = page.locator('[data-test="price-per-unit"]')
        self.quantity_box = page.locator('[data-test="quantity"]')
        self.add_to_cart_button = page.locator('[data-test="add-to-cart"]')
        self.cart_badge = page.locator('[data-test="cart-quantity"]')
        self.cart_link = page.locator('[data-test="nav-cart"]')

    def add_to_cart(self, quantity):
        self.quantity_box.fill(str(quantity))
        self.add_to_cart_button.click()

    def open_cart(self):
        self.cart_link.click()
