import allure
import pytest

from constants import MSG_USER_EXISTS, MSG_REQUIRED_FIELDS
from utils.data_generator import generate_user_data


@allure.feature("Создание пользователя")
class TestCreateUser:

    @allure.title("Создание уникального пользователя")
    @allure.story("Успешная регистрация")
    def test_create_unique_user(self, api_client):
        with allure.step("Сгенерировать уникальные данные пользователя"):
            user_data = generate_user_data()

        with allure.step("Отправить запрос на регистрацию"):
            response = api_client.register_user(user_data)

        with allure.step("Проверить статус-код 200"):
            assert response.status_code == 200

        with allure.step("Проверить тело ответа: success, токены, данные пользователя"):
            body = response.json()
            assert body["success"] is True
            assert "accessToken" in body
            assert "refreshToken" in body
            assert body["user"]["email"] == user_data["email"]
            assert body["user"]["name"] == user_data["name"]

    @allure.title("Создание уже зарегистрированного пользователя")
    @allure.story("Регистрация существующего пользователя")
    def test_create_existing_user(self, api_client, unique_user):
        with allure.step("Отправить запрос на регистрацию с данными уже существующего пользователя"):
            response = api_client.register_user(unique_user["data"])

        with allure.step("Проверить статус-код 403"):
            assert response.status_code == 403

        with allure.step("Проверить сообщение об ошибке"):
            body = response.json()
            assert body["success"] is False
            assert body["message"] == MSG_USER_EXISTS

    @allure.title("Создание пользователя без обязательного поля: {missing_field}")
    @allure.story("Регистрация с неполными данными")
    @pytest.mark.parametrize("missing_field", ["email", "password", "name"])
    def test_create_user_missing_field(self, api_client, missing_field):
        with allure.step(f"Сгенерировать данные и удалить поле {missing_field}"):
            user_data = generate_user_data()
            user_data.pop(missing_field)

        with allure.step("Отправить запрос на регистрацию"):
            response = api_client.register_user(user_data)

        with allure.step("Проверить статус-код 403 и сообщение об ошибке"):
            assert response.status_code == 403
            body = response.json()
            assert body["success"] is False
            assert body["message"] == MSG_REQUIRED_FIELDS