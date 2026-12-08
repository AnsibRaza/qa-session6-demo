# Five checks for the search. The requirements are in requirements/shop.md.

import pytest
from playwright.sync_api import expect

from helpers import read_search_words


@pytest.mark.parametrize("search_word", read_search_words("search_words.csv"))
def test_search_shows_only_matching_products(home, search_word):
    home.open()
    home.search(search_word)

    expect(home.product_names.filter(has_not_text=search_word)).to_have_count(0)
    expect(home.product_names.first).to_be_visible()


def test_search_with_no_match_says_so(home):
    home.open()
    home.search("zzzzqq")

    expect(home.no_results).to_have_text("There are no products found.")


def test_search_for_a_plural_word_finds_the_product(home):
    home.open()
    home.search("hammers")

    expect(home.product_names.first).to_be_visible()


@pytest.mark.xfail(
    raises=AssertionError,
    strict=True,
    reason="Open question: the requirements do not say what an empty search should show",
)
def test_empty_search_tells_the_shopper_what_to_do(home):
    home.open()
    home.search("")

    expect(home.search_caption).to_be_visible()


@pytest.mark.xfail(
    raises=AssertionError,
    strict=True,
    reason="Open question from Session 5: a search for <b> still shows products",
)
def test_search_with_special_characters_finds_nothing(home):
    home.open()
    home.search("<b>")

    expect(home.no_results).to_be_visible()
