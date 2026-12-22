import pytest

from utils.api_client import ApiClient
from utils.data_generator import generate_user_data


@pytest.fixture
def api_client():
    return ApiClient()


@pytest.fixture
def unique_user(api_client):
    user_data = generate_user_data()
    response = api_client.register_user(user_data)
    if response.status_code != 200:
        raise RuntimeError(f"Не удалось создать пользователя: {response.text}")
    token = response.json().get("accessToken")
    return {"data": user_data, "token": token, "response": response}


@pytest.fixture
def ingredients(api_client):
    response = api_client.get_ingredients()
    if response.status_code != 200:
        raise RuntimeError(f"Не удалось получить ингредиенты: {response.text}")
    return [item["_id"] for item in response.json().get("data", [])]