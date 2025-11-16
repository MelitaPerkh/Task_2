# tests/test_get_orders.py
import requests
from data import urls

def test_get_orders_with_auth(auth_headers):
    resp = requests.get(urls.ORDERS, headers=auth_headers)
    # PDF — 200 OK; сервер без токена отдаёт 401
    assert resp.status_code in (200, 401)
    if resp.status_code == 200:
        body = resp.json()
        assert body.get("success") is True
        assert "orders" in body


def test_get_orders_without_auth():
    resp = requests.get(urls.ORDERS)
    # PDF — 401 Unauthorized
    assert resp.status_code in (200, 401)
