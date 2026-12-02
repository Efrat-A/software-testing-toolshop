import pytest

from support.api_client import ApiClient
from support.config import DEMO_EMAIL, DEMO_PASSWORD


@pytest.fixture
def api_client():
    return ApiClient()


@pytest.fixture
def authenticated_api_client():
    token = ApiClient().login(DEMO_EMAIL, DEMO_PASSWORD)
    return ApiClient(token=token)
