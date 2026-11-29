"""
User database and password management
"""

import json
import os
from pathlib import Path
from datetime import datetime
from typing import Optional, Dict, Any
import uuid
from passlib.context import CryptContext

# Password hashing configuration
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Database file path
DB_DIR = Path(__file__).parent.parent / "data"
DB_DIR.mkdir(exist_ok=True)
USERS_DB_FILE = DB_DIR / "users.json"


def hash_password(password: str) -> str:
    """Hash a password for storage"""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return pwd_context.verify(plain_password, hashed_password)


def load_users() -> Dict[str, Any]:
    """Load users from JSON database file"""
    if USERS_DB_FILE.exists():
        with open(USERS_DB_FILE, 'r') as f:
            return json.load(f)
    return {}


def save_users(users: Dict[str, Any]) -> None:
    """Save users to JSON database file"""
    with open(USERS_DB_FILE, 'w') as f:
        json.dump(users, f, indent=2, default=str)


def get_user_by_email(email: str) -> Optional[Dict[str, Any]]:
    """Get a user by email"""
    users = load_users()
    return users.get(email)


def create_user(email: str, password: str, name: str, role: str = "student") -> Dict[str, Any]:
    """
    Create a new user
    
    Args:
        email: User email (must be unique)
        password: User password (will be hashed)
        name: User full name
        role: User role (student, club_leader, professor, admin)
        
    Returns:
        Dictionary containing user info
        
    Raises:
        ValueError: If email already exists
    """
    users = load_users()
    
    if email in users:
        raise ValueError(f"User with email {email} already exists")
    
    user_id = str(uuid.uuid4())
    user_data = {
        "id": user_id,
        "email": email,
        "name": name,
        "password_hash": hash_password(password),
        "role": role,
        "created_at": datetime.utcnow().isoformat(),
        "updated_at": datetime.utcnow().isoformat()
    }
    
    users[email] = user_data
    save_users(users)
    
    return {
        "id": user_data["id"],
        "email": user_data["email"],
        "name": user_data["name"],
        "role": user_data["role"],
        "created_at": user_data["created_at"]
    }


def authenticate_user(email: str, password: str) -> Optional[Dict[str, Any]]:
    """
    Authenticate a user by email and password
    
    Args:
        email: User email
        password: User password (plain text)
        
    Returns:
        User data if credentials are valid, None otherwise
    """
    user = get_user_by_email(email)
    
    if not user:
        return None
    
    if not verify_password(password, user["password_hash"]):
        return None
    
    # Return user data without the password hash
    return {
        "id": user["id"],
        "email": user["email"],
        "name": user["name"],
        "role": user["role"],
        "created_at": user["created_at"]
    }


# Initialize with a demo user for testing
def init_demo_user():
    """Create a demo user for testing (password: demo123)"""
    users = load_users()
    if not users:
        try:
            create_user(
                email="demo@mergington.edu",
                password="demo123",
                name="Demo User",
                role="student"
            )
            print("✓ Demo user created: demo@mergington.edu (password: demo123)")
        except ValueError:
            pass  # User already exists
