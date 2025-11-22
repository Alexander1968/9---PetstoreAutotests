def get_positive_order_data():
    """Возвращает тестовые данные для позитивных тестов"""
    return [
        {
            "id": 1,
            "petId": 1,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": 2,
            "petId": 2,
            "quantity": 5,
            "shipDate": "2023-12-02T15:30:00.000Z",
            "status": "approved",
            "complete": False
        },
        {
            "id": 3,
            "petId": 3,
            "quantity": 10,
            "shipDate": "2023-12-03T20:45:00.000Z",
            "status": "delivered",
            "complete": True
        }
    ]

def get_boundary_order_data():
    """Возвращает тестовые данные для граничных случаев"""
    return [
        {
            "id": 1000000,  # Большой ID
            "petId": 1,
            "quantity": 0,  # Минимальное количество
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": False
        },
        {
            "id": 9999999,  # Очень большой ID
            "petId": 2,
            "quantity": 100,  # Большое количество
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        }
    ]

def get_negative_order_data():
    """Возвращает тестовые данные для негативных тестов"""
    return [
        {
            "id": -1,  # Отрицательный ID
            "petId": 1,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": "invalid_id",  # Невалидный тип ID
            "petId": 1,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": 1,
            "petId": -1,  # Отрицательный petId
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        },
        {
            "id": 1,
            "petId": 1,
            "quantity": -5,  # Отрицательное количество
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "placed",
            "complete": True
        }
    ]

def get_invalid_status_data():
    """Возвращает данные с невалидными статусами"""
    return [
        {
            "id": 1,
            "petId": 1,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "invalid_status",  # Невалидный статус
            "complete": True
        },
        {
            "id": 2,
            "petId": 2,
            "quantity": 1,
            "shipDate": "2023-12-01T10:00:00.000Z",
            "status": "",  # Пустой статус
            "complete": True
        }
    ]