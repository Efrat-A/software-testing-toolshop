"""Progression (UI): the add-to-cart path also works for a signed-in user —
the counterpart to the guest flow covered in the sanity set.
"""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.progression
@pytest.mark.ui
@pytest.mark.signed_in
def test_signed_in_user_can_add_product_to_cart(signed_in_page):
    home = HomePage(signed_in_page).goto()
    home.open_first_product()

    product = ProductPage(signed_in_page)
    product.add_to_cart()

    expect(product.nav.cart_quantity).to_have_text("1")
