import allure
import pytest

from constants import MSG_INVALID_CREDENTIALS


@allure.feature("Логин пользователя")
class TestLogin:

    @allure.title("Вход под существующим пользователем")
    @allure.story("Успешный логин")
    def test_login_existing_user(self, api_client, unique_user):
        with allure.step("Отправить запрос на логин с данными существующего пользователя"):
            response = api_client.login_user(unique_user["data"])

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200

        with allure.step("Проверить тело ответа: success, токены, данные пользователя"):
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body
            assert "refreshToken" in body
            assert body["user"]["email"] == unique_user["data"]["email"]
            assert body["user"]["name"] == unique_user["data"]["name"]

    @allure.title("Вход с неверным логином и паролем: {email!r}")
    @allure.story("Неуспешный логин")
    @pytest.mark.parametrize(
        "email, password",
        [
            ("wrong@example.com", "wrongpassword"),
            ("", ""),
        ],
    )
    def test_login_invalid_credentials(self, api_client, email, password):
        with allure.step(f"Отправить запрос на логин с email={email!r}, password={password!r}"):
            response = api_client.login_user({"email": email, "password": password})

        with allure.step("Проверить статус-код 401"):
            assert response.status_code == 401

        with allure.step("Проверить сообщение об ошибке"):
            body = response.json()
            assert body["success"] is False
            assert body["message"] == MSG_INVALID_CREDENTIALS