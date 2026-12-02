from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.nav import NavBar


class ProductPage(BasePage):
    """Represents whatever product the browser currently has open.

    Intentionally has no notion of a product id/URL: tests navigate to a
    product by clicking a card (see `HomePage.open_first_product`) so they
    keep working even if the app's seed data/ids change on a redeploy.
    """

    def __init__(self, page: Page):
        super().__init__(page)
        self.nav = NavBar(page)

    @property
    def unit_price(self):
        return self.page.locator("[data-test=unit-price]")

    @property
    def add_to_cart_button(self):
        return self.page.locator("[data-test=add-to-cart]")

    @property
    def add_to_favorites_button(self):
        return self.page.locator("[data-test=add-to-favorites]")

    @property
    def add_to_compare_button(self):
        return self.page.locator("[data-test=add-to-compare]")

    def add_to_cart(self) -> None:
        self.add_to_cart_button.click()
