import allure
import pytest

from constants import MSG_INGREDIENTS_REQUIRED


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с авторизацией и ингредиентами")
    @allure.story("Успешное создание заказа")
    def test_create_order_with_auth_and_ingredients(self, api_client, unique_user, ingredients):
        with allure.step("Отправить запрос на создание заказа с токеном и двумя ингредиентами"):
            response = api_client.create_order(
                {"ingredients": ingredients[:2]},
                token=unique_user["token"],
            )

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200

        with allure.step("Проверить, что заказ создан и есть номер"):
            body = response.json()
            assert body["success"] is True
            assert "order" in body
            assert "number" in body["order"]

    @allure.title("Создание заказа без авторизации")
    @allure.story("Заказ без токена")
    def test_create_order_without_auth(self, api_client, ingredients):
        with allure.step("Отправить запрос на создание заказа без токена"):
            response = api_client.create_order({"ingredients": ingredients[:2]})

        with allure.step("Проверить фактическое поведение API: 200 и успешный заказ"):
            assert response.status_code == 200
            body = response.json()
            assert body["success"] is True
            assert "order" in body
            assert "number" in body["order"]

    @allure.title("Создание заказа без ингредиентов")
    @allure.story("Заказ с пустым списком ингредиентов")
    def test_create_order_without_ingredients(self, api_client, unique_user):
        with allure.step("Отправить запрос на создание заказа с пустым списком ингредиентов"):
            response = api_client.create_order(
                {"ingredients": []},
                token=unique_user["token"],
            )

        with allure.step("Проверить статус-код 400"):
            assert response.status_code == 400

        with allure.step("Проверить сообщение об ошибке"):
            body = response.json()
            assert body["success"] is False
            assert body["message"] == MSG_INGREDIENTS_REQUIRED

    @allure.title("Создание заказа с неверным хешем ингредиентов")
    @allure.story("Невалидный хеш ингредиента")
    @pytest.mark.xfail(
        reason="API возвращает 500 вместо 4xx при невалидном хеше ингредиента",
        strict=False,
    )
    def test_create_order_invalid_ingredient_hash(self, api_client, unique_user):
        with allure.step("Отправить запрос с невалидным хешем ингредиента"):
            response = api_client.create_order(
                {"ingredients": ["invalid_hash_123"]},
                token=unique_user["token"],
            )

        with allure.step("Проверить, что сервер вернул 4xx, а не 500"):
            assert 400 <= response.status_code < 500, (
                f"Ожидался клиентский код ошибки 4xx, получен {response.status_code}"
            )