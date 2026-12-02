"""Sanity (UI): is the store fundamentally working for a visitor?

Kept to the two cheapest, highest-value checks so this set stays fast.
"""
import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage
from pages.product_page import ProductPage


@pytest.mark.sanity
@pytest.mark.ui
def test_homepage_loads_and_lists_products(page):
    home = HomePage(page).goto()

    expect(home.products.first).to_be_visible()
    assert home.products.count() > 0, "homepage should list at least one product"


@pytest.mark.sanity
@pytest.mark.ui
@pytest.mark.guest
def test_guest_can_add_product_to_cart(page):
    home = HomePage(page).goto()
    home.open_first_product()

    product = ProductPage(page)
    product.add_to_cart()

    expect(product.nav.cart_quantity).to_have_text("1")
