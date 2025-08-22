import pytest
import allure
from helpers import create_order, cancel_order

@allure.feature("Создание заказа")
class TestCreateOrder:

    @pytest.mark.parametrize("color", [[ "BLACK" ], [ "GREY" ], [ "BLACK", "GREY" ], []])
    @allure.title("Можно создать заказ с использованием разных цветов")
    def test_create_order_colors(self, color):
        response = create_order(color)
        print(response.text)
        assert response.status_code == 201
        assert "track" in response.json()
        cancel_order(response.json()["track"])