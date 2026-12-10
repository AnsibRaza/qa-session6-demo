# Fixtures: setup that pytest does for a test, and the cleanup afterwards.
# A test asks for a fixture by writing its name as an argument.
# pytest-playwright gives us `page`. The three below are built on it.

import pytest

from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.product_details_page import ProductDetailsPage
from pages.rental_page import RentalPage


@pytest.fixture(autouse=True)
def limits(page):
    # An action that cannot find its element gives up after 10 seconds, not 30.
    # Loading a page may still take 30, because the shop can be slow.
    page.set_default_timeout(10_000)
    page.set_default_navigation_timeout(30_000)


@pytest.fixture
def home(page):
    return HomePage(page)


@pytest.fixture
def product_details(page):
    return ProductDetailsPage(page)


@pytest.fixture
def cart(page):
    return CartPage(page)


@pytest.fixture
def rentals(page):
    return RentalPage(page)
