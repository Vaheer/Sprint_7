import pytest
import requests
from helpers import generate_courier_payload
from urls import COURIER_URL, COURIER_LOGIN_URL, ORDERS_CANCEL_URL


@pytest.fixture
def created_courier():
    payload = generate_courier_payload()
    requests.post(COURIER_URL, json=payload)

    login_response = requests.post(
        COURIER_LOGIN_URL,
        json={"login": payload["login"], "password": payload["password"]}
    )
    courier_id = login_response.json().get("id")

    yield payload, courier_id

    if courier_id:
        requests.delete(f"{COURIER_URL}/{courier_id}")


@pytest.fixture
def courier_cleanup():
    couriers_to_delete = []
    yield couriers_to_delete

    for payload in couriers_to_delete:
        login_resp = requests.post(
            COURIER_LOGIN_URL,
            json={"login": payload["login"], "password": payload["password"]}
        )
        courier_id = login_resp.json().get("id")
        if courier_id:
            requests.delete(f"{COURIER_URL}/{courier_id}")


@pytest.fixture
def order_cleanup():
    tracks_to_cancel = []
    yield tracks_to_cancel

    for track in tracks_to_cancel:
        if track:
            requests.put(ORDERS_CANCEL_URL, params={"track": track})