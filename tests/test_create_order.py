import pytest
import requests
import allure
from src.config import Config

class TestCreateOrder:

    @pytest.mark.parametrize("color", [
        ["BLACK"], 
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    @allure.title("Создание заказа")
    def test_create_order(self, color):
        body = {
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
        create_response = requests.post (f"{Config.BASE_URL}/api/v1/orders", json=body)
        assert create_response.status_code == 201
        assert "track" in create_response.json()