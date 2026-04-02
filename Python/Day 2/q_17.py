from fastapi.testclient import TestClient
from q_13 import app

client = TestClient(app)

def test_health_check():
    res = client.get("/health")
    assert res.status_code == 200

def test_create_task():
    res = client.post("/tasks", json={
        "title": "Test",
        "description": "Test desc",
        "status": "pending"
    })
    assert res.status_code == 201

def test_get_tasks():
    res = client.get("/tasks")
    assert res.status_code == 200

def test_get_task_not_found():
    res = client.get("/tasks/999")
    assert res.status_code == 404

def test_update_task():
    res = client.put("/tasks/1", json={
        "title": "Updated",
        "description": "Updated desc",
        "status": "completed"
    })
    assert res.status_code in [200, 404]

def test_delete_task():
    res = client.delete("/tasks/1")
    assert res.status_code in [200, 404]