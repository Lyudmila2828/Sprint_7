import pytest
import requests
from data import BASE_URL
from helpers import register_new_courier_and_return_login_password, login_courier, delete_courier, create_order, cancel_order

@pytest.fixture
def courier():
    login_pass = register_new_courier_and_return_login_password()
    response = login_courier(login_pass[0], login_pass[1])
    courier_id = response.json()["id"]
    yield {"login": login_pass[0], "password": login_pass[1], id: courier_id, response: response}
    delete_courier(courier_id)

@pytest.fixture
def order():
    order_resp = create_order([])
    track = order_resp.json()["track"]
    order_id = requests.get(f"{BASE_URL}/api/v1/orders/track?t={track}").json()["order"]["id"]
    yield {"track": track, "id": order_id}
    cancel_order(track)