# tests/test_create_user.py
import requests
from data import urls
from data.test_helpers import random_email, random_password, random_name

def test_create_unique_user():
    payload = {
        "email": random_email(),
        "password": random_password(),
        "name": random_name()
    }
    resp = requests.post(urls.CREATE_USER, json=payload)
    assert resp.status_code == 200
    body = resp.json()
    assert body.get("success") is True

def test_create_existing_user(test_user):
    # Попытка создать пользователя с тем же email должна вернуть 403 
    payload = {"email": test_user["email"], "password": test_user["password"], "name": "dup"}
    resp = requests.post(urls.CREATE_USER, json=payload)
    assert resp.status_code == 403

def test_create_user_missing_field():
    # Пропускаем обязательное поле name
    payload = {"email": random_email(), "password": random_password()}
    resp = requests.post(urls.CREATE_USER, json=payload)
    assert resp.status_code in (400, 403)
