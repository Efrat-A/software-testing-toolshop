from __future__ import annotations

from pages.base_page import BasePage


class LoginPage(BasePage):
    url_path = "/auth/login"

    def login(self, email: str, password: str) -> None:
        self.page.locator("[data-test=email]").fill(email)
        self.page.locator("[data-test=password]").fill(password)
        self.page.locator("[data-test=login-submit]").click()
        self.page.wait_for_url("**/account**")
