from __future__ import annotations

import requests

from support.config import API_BASE_URL, REQUEST_TIMEOUT


class ApiClient:
    """Thin wrapper around `requests` for the Toolshop REST API.

    Kept deliberately small: the suite has few, stable endpoints, so a bigger
    abstraction (e.g. generated client) would cost more than it saves here.
    """

    def __init__(self, base_url: str = API_BASE_URL, token: str | None = None):
        self.base_url = base_url
        self.session = requests.Session()
        if token:
            self.session.headers["Authorization"] = f"Bearer {token}"

    def get(self, path: str, **kwargs):
        return self.session.get(f"{self.base_url}{path}", timeout=REQUEST_TIMEOUT, **kwargs)

    def post(self, path: str, **kwargs):
        return self.session.post(f"{self.base_url}{path}", timeout=REQUEST_TIMEOUT, **kwargs)

    def login(self, email: str, password: str) -> str:
        response = self.post("/users/login", json={"email": email, "password": password})
        response.raise_for_status()
        return response.json()["access_token"]
