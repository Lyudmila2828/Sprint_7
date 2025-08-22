import requests
import random
import string
import data
import allure

# метод регистрации нового курьера возвращает список из логина и пароля
# если регистрация не удалась, возвращает пустой список
def register_new_courier_and_return_login_password():
    # метод генерирует строку, состоящую только из букв нижнего регистра, в качестве параметра передаём длину строки
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string

    # создаём список, чтобы метод мог его вернуть
    login_pass = []

    # генерируем логин, пароль и имя курьера
    login = generate_random_string(10)
    password = generate_random_string(10)
    first_name = generate_random_string(10)

    # собираем тело запроса
    payload = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    # отправляем запрос на регистрацию курьера и сохраняем ответ в переменную response
    response = requests.post('https://qa-scooter.praktikum-services.ru/api/v1/courier', data=payload)

    # если регистрация прошла успешно (код ответа 201), добавляем в список логин и пароль курьера
    if response.status_code == 201:
        login_pass.append(login)
        login_pass.append(password)
        login_pass.append(first_name)
        login_pass.append(response)

    # возвращаем список
    return login_pass

@allure.step('Создание заказа')
def create_order(color):
    payload = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 4,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2020-06-06",
    "comment": "Saske, come back to Konoha",
    "color": color
    
}
    return requests.post(data.ORDER_CREATE, json=payload)

@allure.step('Логин курьера')
def login_courier(login, password):
    payload = {"login": login, "password": password}
    return requests.post(data.COURIER_LOGIN, json=payload)

@allure.step('Удаление курьера')
def delete_courier(courier_id):
    return requests.delete(f"{data.COURIER_DELETE}/{courier_id}")

@allure.step('Отмена заказа')
def cancel_order(track):
    return requests.put(f"{data.ORDER_CANCEL}?track={track}")