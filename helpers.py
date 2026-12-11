import uuid


def generate_user_data() -> dict:
    unique_id = uuid.uuid4().hex[:8]
    return {
        "email": f"ui_test_{unique_id}@yandex.ru",
        "password": f"Pass_{unique_id}",
        "name": f"Tester_{unique_id}",
    }
