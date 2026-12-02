"""Progression (API): login — the basis for every signed-in test/fixture."""
import pytest

from support.config import DEMO_EMAIL, DEMO_PASSWORD


@pytest.mark.progression
@pytest.mark.api
@pytest.mark.signed_in
def test_valid_login_returns_access_token(api_client):
    response = api_client.post("/users/login", json={"email": DEMO_EMAIL, "password": DEMO_PASSWORD})

    assert response.status_code == 200
    body = response.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


@pytest.mark.progression
@pytest.mark.api
def test_invalid_login_is_rejected(api_client):
    response = api_client.post("/users/login", json={"email": DEMO_EMAIL, "password": "definitely-wrong"})

    assert response.status_code == 401
