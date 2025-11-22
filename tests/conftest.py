import pytest
from utils.api_client import PetStoreAPI

#     """Фикстура для создания API клиента"""
@pytest.fixture
def api_client():
    return PetStoreAPI()


#     """Фикстура для очистки созданных заказов после тестов"""
@pytest.fixture
def cleanup_orders(api_client):
    created_orders = []

    yield created_orders

    # Очистка после выполнения тестов
    for order_id in created_orders:
        try:
            api_client.delete_order(order_id)
        except:
            pass  # Игнорируем ошибки при удалении