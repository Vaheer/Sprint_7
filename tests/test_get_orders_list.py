import allure
import requests
from urls import ORDERS_URL


@allure.feature("Список заказов")
class TestGetOrdersList:

    @allure.title("Получение списка заказов возвращает 200 и список в поле orders")
    def test_get_orders_list_returns_200_and_orders_list(self):
        response = requests.get(ORDERS_URL)

        assert response.status_code == 200 and isinstance(response.json().get("orders"), list)