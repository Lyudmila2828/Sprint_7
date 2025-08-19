import allure
from helpers import requests, data

@allure.feature("Проверка списка заказов")
class TestOrderList:

    @allure.title("Возвращение списка заказов")
    def test_get_order_list(self):
        response = requests.get(data.ORDER_LIST)
        assert response.status_code == 200
        assert "orders" in response.json()