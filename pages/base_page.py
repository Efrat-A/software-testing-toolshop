from __future__ import annotations

from playwright.sync_api import Page

from support.config import BASE_URL


class BasePage:
    url_path = "/"

    def __init__(self, page: Page):
        self.page = page

    def goto(self) -> "BasePage":
        self.page.goto(f"{BASE_URL}{self.url_path}")
        return self
