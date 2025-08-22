import allure
import  requests
import data
from data import COURIER_CREATE
from helpers import register_new_courier_and_return_login_password, delete_courier, login_courier

@allure.feature("Создание курьера")
class TestCreateCourier:

    @allure.title("Создание курьера")
    def test_create_courier_success(self):
        login_pass = register_new_courier_and_return_login_password()
        response = login_pass[3]
        assert response.status_code == 201
        assert response.json() == {"ok": True}

    @allure.title("Ошибка при создании двух одинаковых курьеров")
    def test_create_duplicate_fails(self):
        login_pass = register_new_courier_and_return_login_password()
        response = requests.post(data.COURIER_CREATE, json={"login": login_pass[0], "password": login_pass[1], "firstName": login_pass[2]})
        assert response.status_code == 409
        assert "Этот логин уже используется" in response.text

    @allure.title("Создание курьера без логина и пароля")
    def test_missing_login_password_fails(self):
        payload = {"firstName": "test"}
        response = requests.post(data.COURIER_CREATE, json=payload)
        assert response.status_code == 400
        assert "Недостаточно данных для создания учетной записи" in response.text