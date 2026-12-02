"""Progression (UI): picking a category from the menu scopes both the
product list (page title) and the filter panel's own subcategory options
to that category, so a shopper filtering further only sees options that
make sense for what they're browsing.
"""
import pytest
from playwright.sync_api import expect

from pages.category_page import CategoryPage
from pages.home_page import HomePage


@pytest.mark.progression
@pytest.mark.ui
@pytest.mark.parametrize(
    "slug, expected_title, expected_subcategory",
    [("hand-tools", "Hand Tools", "Hammer"), ("power-tools", "Power Tools", "Grinder")],
)
def test_selecting_category_updates_filter(page, slug, expected_title, expected_subcategory):
    home = HomePage(page).goto()

    home.nav.go_category(slug)

    category = CategoryPage(page)
    expect(category.page_title).to_contain_text(expected_title)
    expect(category.subcategory_filter_option(expected_subcategory)).to_be_visible()
