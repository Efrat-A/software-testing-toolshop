"""Progression (UI): each menu tab navigates to the right URL and renders
real page content — not a misroute/blank page (this app's SPA router
redirects unknown routes to '/' rather than returning an HTTP 404, so the
meaningful check is "did the expected page's content load", not a status
code).
"""
from urllib.parse import urlparse

import pytest
from playwright.sync_api import expect

from pages.home_page import HomePage


@pytest.mark.progression
@pytest.mark.ui
@pytest.mark.parametrize(
    "go_to_tab, expected_path, expected_locator",
    [
        pytest.param(lambda nav: nav.go_home(), "/", "[data-test=sort]", id="home"),
        pytest.param(lambda nav: nav.go_contact(), "/contact", "[data-test=contact-submit]", id="contact"),
        pytest.param(lambda nav: nav.go_sign_in(), "/auth/login", "[data-test=login-form]", id="sign-in"),
    ],
)
def test_menu_tab_navigates(page, go_to_tab, expected_path, expected_locator):
    home = HomePage(page).goto()

    go_to_tab(home.nav)

    expect(page.locator(expected_locator).first).to_be_visible()
    actual_path = urlparse(page.url).path.rstrip("/") or "/"
    assert actual_path == expected_path, f"expected to land on {expected_path}, got {actual_path}"
