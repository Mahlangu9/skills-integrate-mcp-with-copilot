"""
Tests for JWT authentication and login endpoint
"""

import pytest
from fastapi.testclient import TestClient
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from app import app
from database import create_user, load_users
import json
import os

client = TestClient(app)


@pytest.fixture(scope="function")
def setup_test_user():
    """Create a test user before each test"""
    users_db = Path(__file__).parent / "data" / "users.json"
    users_db.parent.mkdir(exist_ok=True)
    
    # Clean up before test
    if users_db.exists():
        users_db.unlink()
    
    # Create a test user
    create_user(
        email="test@mergington.edu",
        password="testpass123",
        name="Test User",
        role="student"
    )
    
    yield
    
    # Clean up after test
    if users_db.exists():
        users_db.unlink()


def test_login_success(setup_test_user):
    """Test successful login"""
    response = client.post("/auth/login", json={
        "email": "test@mergington.edu",
        "password": "testpass123"
    })
    
    assert response.status_code == 200
    data = response.json()
    
    # Check response structure
    assert "access_token" in data
    assert "token_type" in data
    assert "user" in data
    assert data["token_type"] == "bearer"
    
    # Check user data
    user = data["user"]
    assert user["email"] == "test@mergington.edu"
    assert user["name"] == "Test User"
    assert user["role"] == "student"
    assert "id" in user
    assert "created_at" in user


def test_login_invalid_email(setup_test_user):
    """Test login with non-existent email"""
    response = client.post("/auth/login", json={
        "email": "nonexistent@mergington.edu",
        "password": "testpass123"
    })
    
    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]


def test_login_wrong_password(setup_test_user):
    """Test login with wrong password"""
    response = client.post("/auth/login", json={
        "email": "test@mergington.edu",
        "password": "wrongpassword"
    })
    
    assert response.status_code == 401
    assert "Invalid email or password" in response.json()["detail"]


def test_login_demo_user():
    """Test login with demo user (created by default)"""
    response = client.post("/auth/login", json={
        "email": "demo@mergington.edu",
        "password": "demo123"
    })
    
    # Demo user should exist
    assert response.status_code == 200
    data = response.json()
    assert data["user"]["email"] == "demo@mergington.edu"
    assert "access_token" in data


def test_token_format(setup_test_user):
    """Test that returned token is a valid JWT"""
    response = client.post("/auth/login", json={
        "email": "test@mergington.edu",
        "password": "testpass123"
    })
    
    assert response.status_code == 200
    token = response.json()["access_token"]
    
    # JWT should have 3 parts separated by dots
    parts = token.split(".")
    assert len(parts) == 3
    
    # Import and verify token
    from auth import verify_token
    decoded = verify_token(token)
    assert decoded is not None
    assert decoded["email"] == "test@mergington.edu"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
