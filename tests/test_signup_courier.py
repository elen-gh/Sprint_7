import pytest
import requests
import allure
from src.config import Config
from src.helpers import generate_random_string
from src.data import LOGIN_EXIST_COURIER, PASSWORD_EXIST_COURIER

class TestSignupCourier:
        
    @allure.title("Успешное создание курьера")
    def test_signup_courier_valid(self):
        body = {
    "login": generate_random_string(10),
    "password": generate_random_string(10),
    "firstName": generate_random_string(10)
    }
        signup_response = requests.post (f"{Config.BASE_URL}/api/v1/courier", json=body)
        assert signup_response.status_code == 201
        assert signup_response.json()["ok"] is True

        login_response = requests.post(f"{Config.BASE_URL}/api/v1/courier/login", json=body)
        courier_id = login_response.json()["id"]

        delete_response = requests.delete(f"{Config.BASE_URL}/api/v1/courier/{courier_id}")
        assert delete_response.status_code == 200 

    @allure.title("Cоздание курьера с недостающими данными")
    @pytest.mark.parametrize("login, password, firstName", [
        ("", generate_random_string(10), generate_random_string(10)),
        (generate_random_string(10), "", generate_random_string(10))
    ])

    def test_login_courier_missing_data(self, login, password, firstName):
        body = {
            "login": login,
            "password": password,
            "firstName": firstName
        }
        signup_response = requests.post (f"{Config.BASE_URL}/api/v1/courier", json=body)
        assert signup_response.status_code == 400
        assert signup_response.json()["message"] == "Недостаточно данных для создания учетной записи"

    @allure.title("Нельзя создать двух одинаковых курьеров")
    def test_signup_courier_double(self):
        body = {
        "login": LOGIN_EXIST_COURIER,
        "password": PASSWORD_EXIST_COURIER
        }
        signup_response = requests.post (f"{Config.BASE_URL}/api/v1/courier", json=body)
        assert signup_response.status_code == 409
        assert signup_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

    @allure.title("Создание курьера с существующим логином")
    def test_signup_courier_exist_login(self):
        body = {
        "login": LOGIN_EXIST_COURIER,
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
        }
        signup_response = requests.post (f"{Config.BASE_URL}/api/v1/courier", json=body)
        assert signup_response.status_code == 409
        assert signup_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."