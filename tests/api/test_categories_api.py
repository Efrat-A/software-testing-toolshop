"""Progression (API): categories, and filtering the catalog by category."""
import pytest


@pytest.mark.progression
@pytest.mark.api
def test_categories_endpoint_returns_expected_top_level_categories(api_client):
    response = api_client.get("/categories")

    assert response.status_code == 200
    categories = response.json()
    top_level_names = {c["name"] for c in categories if c["parent_id"] is None}
    assert {"Hand Tools", "Power Tools", "Other"}.issubset(top_level_names)


@pytest.mark.progression
@pytest.mark.api
def test_filtering_products_by_category_returns_only_matching_products(api_client):
    categories = api_client.get("/categories").json()
    leaf_category = next(c for c in categories if c["parent_id"] is not None)

    response = api_client.get("/products", params={"by_category": leaf_category["id"]})

    assert response.status_code == 200
    body = response.json()
    assert body["total"] > 0
    assert all(p["category"]["id"] == leaf_category["id"] for p in body["data"])
