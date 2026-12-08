# Two checks for the cart. The requirements are in requirements/shop.md.
# Some products are out of stock, so both tests start with the first one that can be bought.

import re

from playwright.sync_api import expect


def test_cart_icon_shows_the_quantity_added(home):
    home.open()
    product = home.open_first_in_stock_product()
    product.add_to_cart(3)

    expect(product.cart_badge).to_have_text("3")


def test_cart_line_total_is_price_times_quantity(home, cart):
    home.open()
    product = home.open_first_in_stock_product()
    unit_price = float(re.sub(r"[^0-9.]", "", product.unit_price.inner_text()))
    product.add_to_cart(2)
    product.open_cart()

    expect(cart.line_price).to_have_text(f"${unit_price * 2:.2f}")
