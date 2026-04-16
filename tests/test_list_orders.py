import requests
import allure
from src.config import Config

class TestListOrders:

    @allure.title("Получение списка заказов")
    def test_list_orders(self):
        
        response = requests.get (f"{Config.BASE_URL}/api/v1/orders")
        assert response.status_code == 200

        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
        