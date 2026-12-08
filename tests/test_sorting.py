# Two checks for the sorting. The requirements are in requirements/shop.md.

import re

from playwright.sync_api import expect


def test_sort_dropdown_offers_price_low_to_high(home):
    home.open()

    expect(home.sort_dropdown).to_contain_text("Price (Low - High)")


def test_price_low_to_high_sorts_the_prices_upwards(home):
    home.open()
    first_price_before = home.product_prices.first.inner_text()
    home.sort_by("price,asc")
    expect(home.product_prices.first).not_to_have_text(first_price_before)

    prices = [float(re.sub(r"[^0-9.]", "", price)) for price in home.product_prices.all_inner_texts()]
    assert prices == sorted(prices)
