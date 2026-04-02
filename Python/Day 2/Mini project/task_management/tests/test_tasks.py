"""Tests for task endpoints"""
import pytest
from fastapi.testclient import TestClient
from task_management.main import app

client = TestClient(app)


class TestTaskCreate:
    """Tests for task creation"""
    
    def test_create_task_success(self):
        """Test successful task creation"""
        response = client.post(
            "/tasks",
            json={
                "title": "Test task",
                "description": "Test description",
                "priority": "high",
            },
            params={"owner": "testuser"},
        )
        assert response.status_code == 201
        assert response.json()["title"] == "Test task"
        assert response.json()["status"] == "pending"
        assert response.json()["owner"] == "testuser"
    
    def test_create_task_missing_title(self):
        """Test creating task without title"""
        response = client.post(
            "/tasks",
            json={
                "description": "Test description",
                "priority": "high",
            },
            params={"owner": "testuser"},
        )
        assert response.status_code == 422
    
    def test_create_task_invalid_priority(self):
        """Test creating task with invalid priority"""
        response = client.post(
            "/tasks",
            json={
                "title": "Test task",
                "priority": "invalid_priority",
            },
            params={"owner": "testuser"},
        )
        assert response.status_code == 422


class TestTaskList:
    """Tests for listing tasks"""
    
    def test_list_all_tasks(self):
        """Test listing all tasks"""
        response = client.get("/tasks")
        assert response.status_code == 200
        data = response.json()
        assert "tasks" in data
        assert "total" in data
        assert "page" in data
        assert "limit" in data
        assert "total_pages" in data
    
    def test_list_tasks_with_status_filter(self):
        """Test filtering tasks by status"""
        # Create a task first
        client.post(
            "/tasks",
            json={"title": "Filtered task", "priority": "medium"},
            params={"owner": "testuser"},
        )
        
        response = client.get("/tasks?status=pending")
        assert response.status_code == 200
        data = response.json()
        for task in data["tasks"]:
            assert task["status"] == "pending"
    
    def test_list_tasks_with_pagination(self):
        """Test task pagination"""
        response = client.get("/tasks?page=1&limit=5")
        assert response.status_code == 200
        data = response.json()
        assert data["page"] == 1
        assert data["limit"] == 5


class TestTaskGet:
    """Tests for getting task by ID"""
    
    def test_get_task_success(self):
        """Test getting task by ID"""
        # Create a task first
        create_response = client.post(
            "/tasks",
            json={"title": "Get test", "priority": "medium"},
            params={"owner": "testuser"},
        )
        task_id = create_response.json()["id"]
        
        # Get the task
        response = client.get(f"/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["id"] == task_id
    
    def test_get_task_not_found(self):
        """Test getting non-existent task"""
        response = client.get("/tasks/999")
        assert response.status_code == 404
        assert "not found" in response.json()["message"]


class TestTaskUpdate:
    """Tests for updating tasks"""
    
    def test_update_task_success(self):
        """Test successful task update"""
        # Create a task
        create_response = client.post(
            "/tasks",
            json={"title": "Original title", "priority": "low"},
            params={"owner": "testuser"},
        )
        task_id = create_response.json()["id"]
        
        # Update the task
        response = client.put(
            f"/tasks/{task_id}",
            json={
                "title": "Updated title",
                "priority": "high",
                "status": "in_progress",
            },
        )
        assert response.status_code == 200
        assert response.json()["title"] == "Updated title"
        assert response.json()["priority"] == "high"
        assert response.json()["status"] == "in_progress"
    
    def test_partial_update_task(self):
        """Test partial task update (PATCH)"""
        # Create a task
        create_response = client.post(
            "/tasks",
            json={"title": "Original title", "priority": "low"},
            params={"owner": "testuser"},
        )
        task_id = create_response.json()["id"]
        
        # Partial update - only status
        response = client.patch(
            f"/tasks/{task_id}",
            json={"status": "completed"},
        )
        assert response.status_code == 200
        assert response.json()["status"] == "completed"
        assert response.json()["title"] == "Original title"  # Title should not change
    
    def test_update_task_not_found(self):
        """Test updating non-existent task"""
        response = client.put(
            "/tasks/999",
            json={"title": "Updated"},
        )
        assert response.status_code == 404


class TestTaskDelete:
    """Tests for deleting tasks"""
    
    def test_delete_task_success(self):
        """Test successful task deletion"""
        # Create a task
        create_response = client.post(
            "/tasks",
            json={"title": "Delete me", "priority": "medium"},
            params={"owner": "testuser"},
        )
        task_id = create_response.json()["id"]
        
        # Delete the task
        response = client.delete(f"/tasks/{task_id}")
        assert response.status_code == 200
        assert "deleted" in response.json()["message"]
    
    def test_delete_task_not_found(self):
        """Test deleting non-existent task"""
        response = client.delete("/tasks/999")
        assert response.status_code == 404
        assert "not found" in response.json()["message"]


class TestHealthCheck:
    """Tests for health check endpoint"""
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"
