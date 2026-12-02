"""Sanity + progression (API): is the catalog up, and is its data trustworthy?

Product/category ids in this app's demo data are regenerated periodically
(confirmed while exploring: the same product's category id changed between
two calls minutes apart), so every test here fetches ids it needs live
rather than hardcoding any.
"""
import pytest


@pytest.mark.sanity
@pytest.mark.api
def test_products_endpoint_is_up_and_has_products(api_client):
    response = api_client.get("/products")

    assert response.status_code == 200
    body = response.json()
    assert body["total"] > 0
    assert len(body["data"]) > 0


@pytest.mark.progression
@pytest.mark.api
def test_all_listed_prices_are_positive(api_client):
    first_page = api_client.get("/products", params={"page": 1}).json()
    last_page = first_page["last_page"]

    checked = 0
    for page in range(1, last_page + 1):
        body = api_client.get("/products", params={"page": page}).json()
        for product in body["data"]:
            assert product["price"] > 0, f"{product['name']!r} has a non-positive price: {product['price']}"
            checked += 1

    assert checked == first_page["total"]
