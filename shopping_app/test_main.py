from db import init_db
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

init_db()


def test_main():
    assert True


def test_create_list():
    response = client.post("/lists/", json={"name": "Магазин продуктов"})
    assert response.status_code == 200
    data = response.json()
    assert "id" in data
    assert data["name"] == "Магазин продуктов"


def test_read_list():
    # сначала создадим новый список, чтобы затем его читать
    create_response = client.post("/lists/", json={"name": "Для теста"})
    list_id = create_response.json()["id"]
    response = client.get(f"/lists/{list_id}")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == list_id
    assert data["name"] == "Для теста"


def test_read_nonexistent_list():
    response = client.get("/lists/999999")
    assert response.status_code == 404
    assert response.json()["detail"] == "List not found"
