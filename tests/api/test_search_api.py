"""Progression (API): product search."""
import pytest


@pytest.mark.progression
@pytest.mark.api
def test_search_returns_relevant_results(api_client):
    response = api_client.get("/products/search", params={"q": "Hammer"})

    assert response.status_code == 200
    body = response.json()
    assert body["total"] > 0
    assert all("hammer" in p["name"].lower() for p in body["data"])


@pytest.mark.progression
@pytest.mark.api
def test_search_with_no_match_returns_empty_result(api_client):
    response = api_client.get("/products/search", params={"q": "zzz-no-such-product-zzz"})

    assert response.status_code == 200
    assert response.json()["total"] == 0
