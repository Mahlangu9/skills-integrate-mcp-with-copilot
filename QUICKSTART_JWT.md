# Quick Start: JWT Authentication

## Setup

### 1. Install Dependencies

```bash
cd /workspaces/skills-integrate-mcp-with-copilot
pip install -r requirements.txt
```

### 2. Run the Application

```bash
cd src
uvicorn app:app --reload
```

The API will be available at: `http://localhost:8000`

## Testing the Login Endpoint

### Option 1: Using curl

```bash
# Test login with demo user
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "demo@mergington.edu",
    "password": "demo123"
  }'
```

**Expected Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": "uuid-string",
    "email": "demo@mergington.edu",
    "name": "Demo User",
    "role": "student",
    "created_at": "2026-11-29T15:00:00"
  }
}
```

### Option 2: Using FastAPI Interactive Docs

1. Navigate to: `http://localhost:8000/docs`
2. Find the "POST /auth/login" endpoint
3. Click "Try it out"
4. Enter credentials:
   - **email**: demo@mergington.edu
   - **password**: demo123
5. Click "Execute"

### Option 3: Using Python

```python
import requests

response = requests.post(
    "http://localhost:8000/auth/login",
    json={
        "email": "demo@mergington.edu",
        "password": "demo123"
    }
)

print(response.json())
```

## Run Tests

```bash
cd src
pytest test_auth.py -v
```

## Demo Credentials

- **Email**: demo@mergington.edu
- **Password**: demo123

## What Gets Created

When you run the application for the first time:

1. **data/users.json** - User database with demo user
2. **access_token** - JWT token valid for 30 minutes

## ✅ Verification Checklist

After running the application:

- [ ] Demo user can log in successfully
- [ ] API returns a valid JWT token
- [ ] Token contains correct user email
- [ ] Invalid password returns 401 error
- [ ] Non-existent email returns 401 error
- [ ] All tests pass

## Key Implementation Details

### Password Hashing
- Uses bcrypt algorithm
- Automatic salt generation
- Stored in `data/users.json`

### JWT Token
- Algorithm: HS256
- Expiration: 30 minutes
- Claims: email, exp

### Response Format
- Always includes `access_token`, `token_type`, and `user`
- User data never includes password hash

## Example API Response

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJlbWFpbCI6ImRlbW9AbWVyZ2luZ3Rvbi5lZHUiLCJleHAiOjE3MDMyMjU5MDB9.X8vZ3kL9pQ2mN5oR7sT1uV4wX9yZ2aB3cD4eF5gH6iJ",
  "token_type": "bearer",
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "demo@mergington.edu",
    "name": "Demo User",
    "role": "student",
    "created_at": "2026-11-29T15:08:30"
  }
}
```

## Troubleshooting

### "Module not found" error
```bash
# Make sure you're in the src directory
cd /workspaces/skills-integrate-mcp-with-copilot/src
uvicorn app:app --reload
```

### "Secret key not set" warning
Set a secure secret key:
```bash
export SECRET_KEY="your-secure-secret-key-here"
```

### Tests failing
Make sure all dependencies are installed:
```bash
pip install -r requirements.txt
pip install pytest
```

## Next Steps

This implementation satisfies Issue #9 requirements. To add more features:

1. **Issue #8**: Implement route protection middleware to guard endpoints with JWT
2. **Issue #10**: Add user registration (POST /auth/signup)
3. **Issue #13**: Implement RBAC with role-based endpoint protection
