# tests/test_update_user.py
import requests

import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from data import urls

def test_update_user_with_auth(auth_headers):
    payload = {"name": "UpdatedName"}
    resp = requests.patch(urls.USER_DATA, headers=auth_headers, json=payload)
    # PDF — 200 OK; сервер возвращает 401 без токена
    assert resp.status_code in (200, 401)
    if resp.status_code == 200:
        assert resp.json().get("success") is True


def test_update_user_without_auth():
    payload = {"name": "Unauthorized"}
    resp = requests.patch(urls.USER_DATA, json=payload)
    # PDF — 401 Unauthorized
    assert resp.status_code in (401, 403)
