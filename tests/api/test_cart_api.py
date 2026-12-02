"""Progression (API): cart creation and adding items — for both a guest
cart and a signed-in user's cart (the two user states the suite runs as).
"""
import pytest


def _first_product(api_client):
    return api_client.get("/products", params={"page": 1}).json()["data"][0]


@pytest.mark.progression
@pytest.mark.api
@pytest.mark.guest
def test_guest_can_create_cart_and_add_item(api_client):
    product = _first_product(api_client)

    cart_id = api_client.post("/carts").json()["id"]
    add_response = api_client.post(f"/carts/{cart_id}", json={"product_id": product["id"], "quantity": 2})

    assert add_response.status_code == 200
    cart = api_client.get(f"/carts/{cart_id}").json()
    assert len(cart["cart_items"]) == 1
    assert cart["cart_items"][0]["product_id"] == product["id"]
    assert cart["cart_items"][0]["quantity"] == 2


@pytest.mark.progression
@pytest.mark.api
@pytest.mark.signed_in
def test_signed_in_user_can_create_cart_and_add_item(authenticated_api_client):
    product = _first_product(authenticated_api_client)

    cart_id = authenticated_api_client.post("/carts").json()["id"]
    add_response = authenticated_api_client.post(
        f"/carts/{cart_id}", json={"product_id": product["id"], "quantity": 1}
    )

    assert add_response.status_code == 200
    cart = authenticated_api_client.get(f"/carts/{cart_id}").json()
    assert cart["cart_items"][0]["product_id"] == product["id"]
