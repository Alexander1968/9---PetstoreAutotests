import requests
import json


class PetStoreAPI:
    def __init__(self, base_url="https://petstore.swagger.io/v2"):
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "application/json",
            "Accept": "application/json"
        })

    def place_order(self, order_data):
        """Размещение нового заказа"""
        url = f"{self.base_url}/store/order"
        response = self.session.post(url, json=order_data)
        return response

    def get_order(self, order_id):
        """Получение заказа по ID"""
        url = f"{self.base_url}/store/order/{order_id}"
        response = self.session.get(url)
        return response

    def delete_order(self, order_id):
        """Удаление заказа по ID"""
        url = f"{self.base_url}/store/order/{order_id}"
        response = self.session.delete(url)
        return response

    def get_inventory(self):
        """Получение инвентаря магазина"""
        url = f"{self.base_url}/store/inventory"
        response = self.session.get(url)
        return response