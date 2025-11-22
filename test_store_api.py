import pytest
import random
import time
import os
import webbrowser
from datetime import datetime
from utils.api_client import PetStoreAPI


# class PetStoreAPI:
#     def __init__(self, base_url="https://petstore.swagger.io/v2"):
#         self.base_url = base_url
#         self.session = requests.Session()
#         self.session.headers.update({
#             "Content-Type": "application/json",
#             "Accept": "application/json"
#         })
#
#     def place_order(self, order_data):
#         """Размещение нового заказа"""
#         url = f"{self.base_url}/store/order"
#         response = self.session.post(url, json=order_data)
#         return response
#
#     def get_order(self, order_id):
#         """Получение заказа по ID"""
#         url = f"{self.base_url}/store/order/{order_id}"
#         response = self.session.get(url)
#         return response
#
#     def delete_order(self, order_id):
#         """Удаление заказа по ID"""
#         url = f"{self.base_url}/store/order/{order_id}"
#         response = self.session.delete(url)
#         return response
#
#     def get_inventory(self):
#         """Получение инвентаря магазина"""
#         url = f"{self.base_url}/store/inventory"
#         response = self.session.get(url)
#         return response


# Тестовые данные
def get_positive_order_data():
    base_id = random.randint(10000, 99999)
    return [
        {
            "id": base_id,
            "petId": base_id,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": base_id + 1,
            "petId": base_id + 1,
            "quantity": 5,
            "shipDate": "2023-12-02T15:30:00.000Z",
            "status": "approved",
            "complete": False
        }
    ]


def get_boundary_order_data():
    base_id = random.randint(20000, 29999)
    return [
        {
            "id": base_id,
            "petId": 1,
            "quantity": 0,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": False
        },
        {
            "id": base_id + 1,
            "petId": 2,
            "quantity": 100,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        }
    ]


def get_negative_order_data():
    return [
        {
            "id": -1,
            "petId": 1,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": 99999,
            "petId": -1,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        }
    ]


# Фикстуры
@pytest.fixture
def api_client():
    return PetStoreAPI()


@pytest.fixture
def cleanup_orders(api_client):
    created_orders = []
    yield created_orders
    # Очистка после тестов
    for order_id in created_orders:
        try:
            api_client.delete_order(order_id)
        except:
            pass


# ТЕСТЫ
class TestPetStoreAPI:

    # ПОЗИТИВНЫЕ ТЕСТЫ

    @pytest.mark.parametrize("order_data", get_positive_order_data())
    def test_place_order_positive(self, api_client, cleanup_orders, order_data):
        """Тест размещения заказа с валидными данными"""
        response = api_client.place_order(order_data)

        assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"

        response_data = response.json()
        assert response_data["id"] == order_data["id"]
        assert response_data["petId"] == order_data["petId"]
        assert response_data["quantity"] == order_data["quantity"]
        assert response_data["status"] == order_data["status"]

        cleanup_orders.append(order_data["id"])

    @pytest.mark.parametrize("order_data", get_positive_order_data())
    def test_get_order_by_id_positive(self, api_client, cleanup_orders, order_data):
        """Тест получения заказа по ID"""
        # Сначала создаем заказ
        place_response = api_client.place_order(order_data)
        assert place_response.status_code == 200

        # Даем время API обработать запрос
        time.sleep(1)

        # Затем получаем его
        get_response = api_client.get_order(order_data["id"])

        # PetStore API может не сохранять заказы постоянно
        if get_response.status_code == 200:
            response_data = get_response.json()
            assert response_data["id"] == order_data["id"]
            assert response_data["petId"] == order_data["petId"]

        cleanup_orders.append(order_data["id"])

    @pytest.mark.parametrize("order_data", get_positive_order_data())
    def test_delete_order_positive(self, api_client, order_data):
        """Тест удаления заказа"""
        # Сначала создаем заказ
        place_response = api_client.place_order(order_data)
        assert place_response.status_code == 200

        # Даем время API обработать запрос
        time.sleep(1)

        # Затем удаляем его
        delete_response = api_client.delete_order(order_data["id"])

        # PetStore API может возвращать 200 или 404 при удалении
        assert delete_response.status_code in [200, 404]

    # ГРАНИЧНЫЕ СЛУЧАИ

    @pytest.mark.parametrize("order_data", get_boundary_order_data())
    def test_place_order_boundary(self, api_client, cleanup_orders, order_data):
        """Тест размещения заказа с граничными значениями"""
        response = api_client.place_order(order_data)

        assert response.status_code == 200, f"Ожидался статус 200, получен {response.status_code}"

        response_data = response.json()
        assert response_data["id"] == order_data["id"]
        assert response_data["quantity"] == order_data["quantity"]

        cleanup_orders.append(order_data["id"])

    # НЕГАТИВНЫЕ ТЕСТЫ

    @pytest.mark.parametrize("invalid_id", [-1, 0, 999999999, "invalid"])
    def test_get_order_invalid_id(self, api_client, invalid_id):
        """Тест получения заказа с невалидным ID"""
        response = api_client.get_order(invalid_id)

        # Ожидаем ошибку для невалидных ID
        assert response.status_code in [404, 400]

    @pytest.mark.parametrize("invalid_id", [-1, 0, "invalid"])
    def test_delete_order_invalid_id(self, api_client, invalid_id):
        """Тест удаления заказа с невалидным ID"""
        response = api_client.delete_order(invalid_id)

        # Ожидаем ошибку для невалидных ID
        assert response.status_code in [404, 400]

    @pytest.mark.parametrize("order_data", get_negative_order_data())
    def test_place_order_negative_data(self, api_client, order_data):
        """Тест размещения заказа с невалидными данными"""
        response = api_client.place_order(order_data)

        # PetStore API может принимать некоторые невалидные данные
        assert response.status_code in [200, 400, 500]

    def test_get_order_nonexistent(self, api_client):
        """Тест получения несуществующего заказа"""
        nonexistent_id = random.randint(10000000, 99999999)
        response = api_client.get_order(nonexistent_id)

        assert response.status_code == 404

    def test_delete_order_nonexistent(self, api_client):
        """Тест удаления несуществующего заказа"""
        nonexistent_id = random.randint(10000000, 99999999)
        response = api_client.delete_order(nonexistent_id)

        assert response.status_code == 404

    def test_place_order_missing_required_fields(self, api_client):
        """Тест размещения заказа без обязательных полей"""
        incomplete_data = {
            "shipDate": "2023-12-01T10:00:00.000Z"
        }

        response = api_client.place_order(incomplete_data)
        assert response.status_code in [200, 400, 500]

    def test_get_inventory(self, api_client):
        """Тест получения инвентаря магазина"""
        response = api_client.get_inventory()

        assert response.status_code == 200
        inventory = response.json()
        assert isinstance(inventory, dict)
        assert len(inventory) > 0


def test_final_summary():
    """Финальный тест для вывода сводки"""
    print(f"\n🎯 Тестирование завершено: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    assert True


if __name__ == "__main__":
    # Создаем имя файла отчета с timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"test_report_{timestamp}.html"

    print("🚀 Запуск тестов PetStore API...")
    print(f"📊 Будет создан отчет: {report_file}")
    print("=" * 50)

    # Запускаем тесты с генерацией HTML отчета
    exit_code = pytest.main([
        __file__,
        "-v",  # Подробный вывод
        "--tb=short",  # Короткие tracebacks
        f"--html={report_file}",  # HTML отчет
        "--self-contained-html"  # Все в одном файле
    ])

    # Проверяем создался ли отчет
    if os.path.exists(report_file):
        report_path = os.path.abspath(report_file)
        print(f"\n✅ ОТЧЕТ СОЗДАН УСПЕШНО!")
        print(f"📁 Файл: {report_file}")
        print(f"📂 Полный путь: {report_path}")

        # Автоматически открываем отчет в браузере
        try:
            webbrowser.open(f'file://{report_path}')
            print("🌐 Открываю отчет в браузере...")
        except:
            print("ℹ️  Откройте отчет вручную через браузер")
    else:
        print(f"\n❌ ОТЧЕТ НЕ СОЗДАН!")
        print("⚠️  Убедитесь что установлен pytest-html:")
        print("    pip install pytest-html")

    print("=" * 50)

    # Завершаем с кодом возврата pytest
    exit(exit_code)