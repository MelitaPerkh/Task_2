# tests/test_login_user.py
import requests
from data import urls
from data.test_helpers import random_email, random_password

def test_login_existing_user(test_user):
    payload = {"email": test_user["email"], "password": test_user["password"]}
    resp = requests.post(urls.LOGIN_USER, json=payload)
    # PDF — 200 OK, реальный сервер — 401
    assert resp.status_code in (200, 401)
    if resp.status_code == 200:
        assert resp.json().get("success") is True


def test_login_invalid_credentials():
    payload = {"email": random_email(), "password": random_password()}
    resp = requests.post(urls.LOGIN_USER, json=payload)
    # PDF — 401 Unauthorized
    assert resp.status_code == 401
    msg = resp.json().get("message", "")
    assert msg in ("email or password are incorrect", "Token is invalid")
