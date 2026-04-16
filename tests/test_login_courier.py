import pytest
import requests
import allure
from src.config import Config
from src.helpers import generate_random_string
from src.data import LOGIN_EXIST_COURIER, PASSWORD_EXIST_COURIER, LOGIN_WRONG, PASSWORD_WRONG

class TestLoginCourier:

    @allure.title("Логин курьера валидные данные")
    def test_login_courier_valid(self):
        body = {
    "login": LOGIN_EXIST_COURIER,
    "password": PASSWORD_EXIST_COURIER
    }
        login_response = requests.post (f"{Config.BASE_URL}/api/v1/courier/login", json=body)
        assert login_response.status_code == 200
        assert "id" in login_response.json()

    @allure.title("Логин курьера с недостающими данными")
    @pytest.mark.parametrize("login, password", [
        (LOGIN_EXIST_COURIER, ""),
        ("", PASSWORD_EXIST_COURIER)
    ])

    def test_login_courier_missing_data(self, login, password):
        body = {
            "login": login,
            "password": password
        }
        login_response = requests.post (f"{Config.BASE_URL}/api/v1/courier/login", json=body)
        assert login_response.status_code == 400
        assert login_response.json()["message"] == "Недостаточно данных для входа"


    @allure.title("Логин курьера с неверными данными")
    @pytest.mark.parametrize("login, password", [
        (LOGIN_EXIST_COURIER, PASSWORD_WRONG),
        (LOGIN_WRONG, PASSWORD_EXIST_COURIER),
        (generate_random_string(10), generate_random_string(10)) 
    ])
    def test_login_courier_invalid_data(self, login, password):
        body = {
            "login": login,
            "password": password
        }
        login_response = requests.post(f"{Config.BASE_URL}/api/v1/courier/login", json=body)

        assert login_response.status_code == 404
        assert login_response.json()["message"] == "Учетная запись не найдена"