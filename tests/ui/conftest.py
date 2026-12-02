import pytest

from pages.login_page import LoginPage
from support.config import DEMO_EMAIL, DEMO_PASSWORD


@pytest.fixture
def signed_in_page(page):
    """A page already authenticated as the app's public demo customer account."""
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(DEMO_EMAIL, DEMO_PASSWORD)
    return page
