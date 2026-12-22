import allure
import requests

from constants import (
    BASE_URL,
    REGISTER_ENDPOINT,
    LOGIN_ENDPOINT,
    ORDERS_ENDPOINT,
    INGREDIENTS_ENDPOINT,
)


class ApiClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url

    @allure.step("Регистрация пользователя")
    def register_user(self, data):
        return requests.post(f"{self.base_url}{REGISTER_ENDPOINT}", json=data)

    @allure.step("Авторизация пользователя")
    def login_user(self, data):
        return requests.post(f"{self.base_url}{LOGIN_ENDPOINT}", json=data)

    @allure.step("Создание заказа")
    def create_order(self, data, token=None):
        headers = {}
        if token:
            headers["Authorization"] = token
        return requests.post(f"{self.base_url}{ORDERS_ENDPOINT}", json=data, headers=headers)

    @allure.step("Получение списка ингредиентов")
    def get_ingredients(self):
        return requests.get(f"{self.base_url}{INGREDIENTS_ENDPOINT}")