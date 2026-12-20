import allure
import pytest
import requests
from data import OrderData
from urls import ORDERS_URL


@allure.feature("Создание заказа")
class TestCreateOrder:

    @allure.title("Создание заказа с цветом {color} возвращает 201 и track")
    @pytest.mark.parametrize("color", OrderData.COLORS)
    def test_create_order_different_colors_returns_201_and_track(self, order_cleanup, color):
        payload = OrderData.BASE_ORDER_PAYLOAD.copy()
        payload["color"] = color

        response = requests.post(ORDERS_URL, json=payload)
        track = response.json().get("track")
        if track:
            order_cleanup.append(track)

        assert response.status_code == 201 and "track" in response.json()