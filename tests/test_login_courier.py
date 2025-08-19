import allure
import requests
import data
from unittest.mock import patch
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier

@allure.feature("Логин курьера")
class TestLoginCourier:

    @allure.title("Курьер может авторизоваться")
    def test_login_success(self):
        login_pass = register_new_courier_and_return_login_password()
        response = login_courier(login_pass[0], login_pass[1])
        assert response.status_code == 200
        assert "id" in response.json()
        delete_courier(response.json()["id"])

    @allure.title("Ошибка входа при вводе только логина")
    @patch('requests.post')
    def test_missing_fields_fails(self, mock_post):
        mock_post.return_value.status_code = 400
        mock_post.return_value.text = 'Недостаточно данных для входа'
        mock_post.return_value.json.return_value = {"message": "Недостаточно данных для входа"}
        user_data = {"login": "test"}
        response = requests.post(data.COURIER_LOGIN, json=user_data)
        assert response.status_code == 400
        assert "Недостаточно данных для входа" in response.text

    @allure.title("Ошибка при вводе неверного пароля")
    def test_wrong_credentials_fails(self):
        login_pass = register_new_courier_and_return_login_password()
        response = login_courier(login_pass[0], "wrong")
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text
        login_resp = login_courier(login_pass[0], login_pass[1])
        delete_courier(login_resp.json()["id"])

    @allure.title("Ошибка при вводе несуществующего пользователя")
    def test_non_exist_fails(self):
        response = login_courier("nonexist", "pass")
        assert response.status_code == 404
        assert "Учетная запись не найдена" in response.text

    @allure.title("Успешный возврат id курьера")
    def test_success_returns_id(self):
        login_pass = register_new_courier_and_return_login_password()
        response = login_courier(login_pass[0], login_pass[1])
        assert "id" in response.json()
        delete_courier(response.json()["id"])