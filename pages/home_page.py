# The shop's home page: its search box, its sort drop-down and its product list.
# This is the only file that knows how the page is built.
# If the site changes a locator, change it here and nowhere else.

from playwright.sync_api import expect

from config import SHOP_URL
from pages.product_details_page import ProductDetailsPage


class HomePage:
    def __init__(self, page):
        self.page = page
        self.search_box = page.locator('[data-test="search-query"]')
        self.search_button = page.locator('[data-test="search-submit"]')
        self.search_caption = page.locator('[data-test="search-caption"]')
        self.no_results = page.locator('[data-test="no-results"]')
        self.sort_dropdown = page.locator('[data-test="sort"]')
        self.product_names = page.locator('[data-test="product-name"]')
        self.product_prices = page.locator('[data-test="product-price"]')

    def open(self):
        self.page.goto(SHOP_URL)

        # Typing before the products have loaded can be ignored, so wait for them first.
        # wait_for() fails with a timeout, so a page that never loads can't pass as an xfail.
        self.product_names.first.wait_for()

    def search(self, search_word):
        self.search_box.fill(search_word)
        self.search_box.press("Enter")

    def sort_by(self, option_value):
        self.sort_dropdown.select_option(option_value)

    def open_first_in_stock_product(self):
        # Some products are out of stock and have a disabled quantity box.
        # Open them one by one until one can be bought.
        product_details = ProductDetailsPage(self.page)
        for position in range(self.product_names.count()):
            self.product_names.nth(position).click()
            expect(product_details.add_to_cart_button).to_be_visible()
            if product_details.quantity_box.is_enabled():
                return product_details
            self.page.go_back()
            expect(self.product_names.first).to_be_visible()

        raise AssertionError("every product on the first page is out of stock")
