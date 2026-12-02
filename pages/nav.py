from __future__ import annotations

from playwright.sync_api import Page


class NavBar:
    """The main menu bar, present on every page. Uses the app's own
    `data-test` attributes so locators stay stable across locales."""

    def __init__(self, page: Page):
        self.page = page

    def go_home(self) -> None:
        self.page.locator("[data-test=nav-home]").click()

    def go_contact(self) -> None:
        self.page.locator("[data-test=nav-contact]").click()

    def go_sign_in(self) -> None:
        self.page.locator("[data-test=nav-sign-in]").click()

    def open_categories(self) -> None:
        self.page.locator("[data-test=nav-categories]").click()

    def go_category(self, slug: str) -> None:
        self.open_categories()
        self.page.locator(f"[data-test=nav-{slug}]").click()

    def set_language(self, code: str) -> None:
        self.page.locator("[data-test=language-select]").click()
        self.page.locator(f"[data-test=lang-{code}]").click()

    @property
    def cart_quantity(self):
        return self.page.locator("[data-test=cart-quantity]")
