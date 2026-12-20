import allure
import pytest
import requests
from data import ResponseMessages
from helpers import generate_courier_payload
from urls import COURIER_URL


@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Успешное создание курьера возвращает 201 и ok: true")
    def test_create_courier_valid_data_returns_201_and_ok_true(self, courier_cleanup):
        payload = generate_courier_payload()
        courier_cleanup.append(payload)

        response = requests.post(COURIER_URL, json=payload)

        assert response.status_code == 201 and response.json() == {"ok": True}

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_create_courier_duplicate_login_returns_409(self, created_courier):
        payload, _ = created_courier

        response = requests.post(COURIER_URL, json=payload)

        assert response.status_code == 409 and ResponseMessages.COURIER_DUPLICATE_LOGIN in response.json().get("message", "")

    @allure.title("Нельзя создать курьера без обязательного поля: {missing_field}")
    @pytest.mark.parametrize("missing_field", ["login", "password"])
    def test_create_courier_missing_required_field_returns_400(self, missing_field):
        payload = generate_courier_payload()
        del payload[missing_field]

        response = requests.post(COURIER_URL, json=payload)

        assert response.status_code == 400 and response.json().get("message") == ResponseMessages.COURIER_NOT_ENOUGH_DATA_CREATE

    @allure.title("Нельзя создать курьера с пустым обязательным полем: {empty_field}")
    @pytest.mark.parametrize("empty_field", ["login", "password"])
    def test_create_courier_empty_required_field_returns_400(self, empty_field):
        payload = generate_courier_payload()
        payload[empty_field] = ""

        response = requests.post(COURIER_URL, json=payload)

        assert response.status_code == 400 and response.json().get("message") == ResponseMessages.COURIER_NOT_ENOUGH_DATA_CREATE