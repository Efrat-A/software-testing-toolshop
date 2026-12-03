from __future__ import annotations

import pytest
from playwright.sync_api import Page

from support.config import BASE_URL


class BasePage:
    url_path = "/"

    def __init__(self, page: Page):
        self.page = page

    def goto(self) -> "BasePage":
        self.page.goto(f"{BASE_URL}{self.url_path}")
        self._skip_if_blocked_by_bot_challenge()
        return self

    def _skip_if_blocked_by_bot_challenge(self) -> None:
        """Confirmed on GitHub-hosted runners: this app's host serves a
        Cloudflare "Performing security verification" interstitial to
        browser traffic from that IP range (plain API calls are unaffected
        -- see TEST_PLAN.md "What changed"). That's an environment
        constraint of the free hosting, not an app regression, and not
        something this suite tries to get past -- skip clearly instead of
        failing red so a reviewer doesn't mistake it for a real bug.
        """
        if self.page.get_by_text("Performing security verification").count():
            pytest.skip(
                "blocked by a Cloudflare bot-challenge in this environment "
                "(confirmed on GitHub-hosted runners); not an app issue -- "
                "passes when run outside that IP range, e.g. locally"
            )
