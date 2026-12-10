# Two checks for the home page. The requirements are in requirements/shop.md.

from playwright.sync_api import expect


def test_home_page_lists_nine_products(home):
    home.open()

    expect(home.product_names).to_have_count(9)


def test_search_button_is_labelled_search(home):
    home.open()

    expect(home.search_button).to_have_text("Search")
