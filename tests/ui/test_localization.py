"""Progression (UI): switching the site language updates the product page's
action buttons (the `.btn-group.mt-2` containing Add to cart / Add to
favourites / Compare) to the selected locale's text.
"""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage

EXPECTED_BUTTON_TEXT = {
    "nl": {"add_to_cart": "Toevoegen aan winkelwagen", "add_to_favorites": "Toevoegen aan favorieten", "add_to_compare": "Vergelijken"},
    "fr": {"add_to_cart": "Ajouter au panier", "add_to_favorites": "Ajouter aux favoris", "add_to_compare": "Comparer"},
}


@pytest.mark.progression
@pytest.mark.ui
@pytest.mark.parametrize("locale", ["nl", "fr"])
def test_product_page_buttons_translate(page, locale):
    home = HomePage(page).goto()
    home.open_first_product()
    product = ProductPage(page)

    product.nav.set_language(locale)

    expected = EXPECTED_BUTTON_TEXT[locale]
    expect(product.add_to_cart_button).to_have_text(expected["add_to_cart"])
    expect(product.add_to_favorites_button).to_have_text(expected["add_to_favorites"])
    expect(product.add_to_compare_button).to_have_text(expected["add_to_compare"])
