"""Tests for user endpoints"""
import pytest
from fastapi.testclient import TestClient
from task_management.main import app

client = TestClient(app)


class TestUserRegister:
    """Tests for user registration"""
    
    def test_register_user_success(self):
        """Test successful user registration"""
        response = client.post(
            "/users/register",
            json={
                "username": "testuser",
                "email": "testuser@mail.com",
                "password": "password123",
            },
        )
        assert response.status_code == 201
        assert response.json()["username"] == "testuser"
        assert response.json()["email"] == "testuser@mail.com"
        assert "password" not in response.json()
    
    def test_register_user_duplicate_username(self):
        """Test registration with duplicate username"""
        # Register first user
        client.post(
            "/users/register",
            json={
                "username": "duplicate",
                "email": "first@mail.com",
                "password": "password123",
            },
        )
        
        # Try to register with same username
        response = client.post(
            "/users/register",
            json={
                "username": "duplicate",
                "email": "second@mail.com",
                "password": "password123",
            },
        )
        assert response.status_code == 409
        assert "already exists" in response.json()["message"]
    
    def test_register_user_invalid_email(self):
        """Test registration with invalid email"""
        response = client.post(
            "/users/register",
            json={
                "username": "testuser",
                "email": "invalid-email",
                "password": "password123",
            },
        )
        assert response.status_code == 422
    
    def test_register_user_short_password(self):
        """Test registration with short password"""
        response = client.post(
            "/users/register",
            json={
                "username": "testuser",
                "email": "testuser@mail.com",
                "password": "short",
            },
        )
        assert response.status_code == 422


class TestUserLogin:
    """Tests for user login"""
    
    def test_login_success(self):
        """Test successful login"""
        # Register a user
        client.post(
            "/users/register",
            json={
                "username": "logintest",
                "email": "logintest@mail.com",
                "password": "password123",
            },
        )
        
        # Login
        response = client.post(
            "/users/login",
            json={
                "username": "logintest",
                "password": "password123",
            },
        )
        assert response.status_code == 200
        assert response.json()["username"] == "logintest"
    
    def test_login_invalid_credentials(self):
        """Test login with invalid credentials"""
        response = client.post(
            "/users/login",
            json={
                "username": "nonexistent",
                "password": "wrongpassword",
            },
        )
        assert response.status_code == 401
        assert "Invalid" in response.json()["message"]


class TestUserList:
    """Tests for listing users"""
    
    def test_list_users(self):
        """Test listing all users"""
        response = client.get("/users")
        assert response.status_code == 200
        assert "users" in response.json()
        assert "total" in response.json()


class TestUserDelete:
    """Tests for user deletion"""
    
    def test_delete_user_success(self):
        """Test successful user deletion"""
        # Register a user
        register_response = client.post(
            "/users/register",
            json={
                "username": "deletetest",
                "email": "deletetest@mail.com",
                "password": "password123",
            },
        )
        user_id = register_response.json()["id"]
        
        # Delete the user
        response = client.delete(f"/users/{user_id}")
        assert response.status_code == 200
        assert "deleted" in response.json()["message"]
    
    def test_delete_user_not_found(self):
        """Test deleting non-existent user"""
        response = client.delete("/users/999")
        assert response.status_code == 404
        assert "not found" in response.json()["message"]
