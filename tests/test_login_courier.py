import allure
import pytest
import requests
from data import ResponseMessages
from helpers import generate_random_string
from urls import COURIER_LOGIN_URL


@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Успешный логин курьера возвращает 200 и id")
    def test_login_courier_valid_credentials_returns_200_and_id(self, created_courier):
        payload, _ = created_courier
        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }

        response = requests.post(COURIER_LOGIN_URL, json=login_data)

        assert response.status_code == 200 and "id" in response.json()

    @allure.title("Логин без обязательного поля '{missing_field}' возвращает 400")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_login_courier_missing_field_returns_400(self, created_courier, missing_field):
        payload, _ = created_courier
        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }
        login_data[missing_field] = ""

        response = requests.post(COURIER_LOGIN_URL, json=login_data)

        assert response.status_code == 400 and response.json().get("message") == ResponseMessages.COURIER_NOT_ENOUGH_DATA_LOGIN

    @allure.title("Логин с неверным полем '{wrong_field}' возвращает 404")
    @pytest.mark.parametrize("wrong_field", ["login", "password"])
    def test_login_courier_wrong_credentials_returns_404(self, created_courier, wrong_field):
        payload, _ = created_courier
        login_data = {
            "login": payload["login"],
            "password": payload["password"]
        }
        login_data[wrong_field] = generate_random_string(12)

        response = requests.post(COURIER_LOGIN_URL, json=login_data)

        assert response.status_code == 404 and response.json().get("message") == ResponseMessages.COURIER_NOT_FOUND

    @allure.title("Логин под несуществующим пользователем возвращает 404")
    def test_login_courier_nonexistent_user_returns_404(self):
        login_data = {
            "login": generate_random_string(12),
            "password": generate_random_string(12)
        }

        response = requests.post(COURIER_LOGIN_URL, json=login_data)

        assert response.status_code == 404 and response.json().get("message") == ResponseMessages.COURIER_NOT_FOUND