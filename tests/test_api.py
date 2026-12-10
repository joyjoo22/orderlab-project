import pytest
from fastapi.testclient import TestClient

from orderlab.api import create_app


@pytest.fixture
def client():
    return TestClient(create_app())


def test_create_and_get(client):
    r = client.post("/orders", json={"price": 10000, "quantity": 2})
    assert r.status_code == 201
    assert r.json() == {"id": 1, "subtotal": 20000}
    g = client.get("/orders/1")
    assert g.status_code == 200
    assert g.json() == {"id": 1, "subtotal": 20000}


def test_state_is_isolated(client):
    # 테스트마다 새 app이 만들어지므로 첫 주문 id는 항상 1
    r = client.post("/orders", json={"price": 500, "quantity": 1})
    assert r.json()["id"] == 1


def test_invalid_quantity(client):
    response = client.post("/orders", json={"price": 100, "quantity": 0})
    assert response.status_code == 422


def test_not_found(client):
    response = client.get("/orders/999")
    assert response.status_code == 404
