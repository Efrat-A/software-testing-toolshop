from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.nav import NavBar


class HomePage(BasePage):
    url_path = "/"

    def __init__(self, page: Page):
        super().__init__(page)
        self.nav = NavBar(page)

    @property
    def products(self):
        return self.page.locator("[data-test^='product-']")

    def open_first_product(self) -> None:
        self.products.first.click()
