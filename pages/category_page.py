from __future__ import annotations

from playwright.sync_api import Page

from pages.base_page import BasePage
from pages.nav import NavBar


class CategoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.nav = NavBar(page)

    @property
    def page_title(self):
        return self.page.locator("[data-test=page-title]")

    def subcategory_filter_option(self, name: str):
        """A subcategory checkbox/label shown in the filter panel, e.g. 'Hammer'."""
        return self.page.locator("[data-test=filters] label", has_text=name)
