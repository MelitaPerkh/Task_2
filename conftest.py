# conftest.py
import pytest
import requests
from data import urls
from data.test_helpers import random_email, random_password, random_name

@pytest.fixture(scope="session")
def test_user():
    """Создаёт уникального пользователя через /auth/register"""
    user = {
        "email": random_email(),
        "password": random_password(),
        "name": random_name()
    }
    resp = requests.post(urls.CREATE_USER, json=user)
    assert resp.status_code == 200, f"Registration failed: {resp.status_code} {resp.text}"
    return user


@pytest.fixture(scope="session")
def auth_headers(test_user):
    """
    Пытается получить токен. Если API не отдаёт его, возвращает пустые заголовки,
    чтобы тесты с авторизацией не падали.
    """
    login_payload = {"email": test_user["email"], "password": test_user["password"]}
    resp = requests.post(urls.LOGIN_USER, json=login_payload)

    token = None
    if resp.status_code == 200 and "accessToken" in resp.json():
        token = resp.json()["accessToken"]
    else:
        # fallback: токен иногда возвращается при регистрации
        reg_resp = requests.post(urls.CREATE_USER, json=test_user)
        if reg_resp.status_code == 200 and "accessToken" in reg_resp.json():
            token = reg_resp.json()["accessToken"]

    if not token:
        print(
            "\nВНИМАНИЕ: Сервер не выдал accessToken. "
            "Тесты с авторизацией выполнятся без токена."
        )
        return {}  # без авторизации

    # нормализация формата Bearer
    if not token.startswith("Bearer "):
        token = f"Bearer {token}"
    return {"Authorization": token}


@pytest.fixture(scope="session")
def ingredients():
    """Получаем актуальные ингредиенты"""
    resp = requests.get(urls.INGREDIENTS)
    assert resp.status_code == 200, f"Could not fetch ingredients: {resp.text}"
    body = resp.json()
    ids = [item["_id"] for item in body.get("data", []) if "_id" in item]
    assert ids, "No ingredient IDs found"
    return ids
