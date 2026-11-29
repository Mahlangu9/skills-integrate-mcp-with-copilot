# JWT Authentication Implementation

## Overview

This document describes the JWT (JSON Web Token) authentication system implemented for the Mergington High School API.

## Features Implemented

✅ **User Login Endpoint** (POST /auth/login)
- Accept email and password
- Verify credentials against database
- Return JWT token on success
- Return 401 Unauthorized on failure

✅ **Password Security**
- Passwords hashed using bcrypt
- Never stored in plain text
- Verified using secure comparison

✅ **JWT Token Generation**
- Tokens include user email as claim
- 30-minute default expiration
- Uses HS256 algorithm
- Can be used for future authenticated requests

✅ **User Database**
- JSON-based persistent storage
- Located in `/data/users.json`
- Secure password hashing
- Atomic write operations

## Acceptance Criteria Checklist

- ✅ Users can log in with email and password
- ✅ JWT token is returned and can be used for authenticated requests
- ✅ Invalid credentials return 401 Unauthorized
- ✅ Tokens have appropriate expiration time (30 minutes)

## API Endpoint

### Login

```http
POST /auth/login
Content-Type: application/json

{
  "email": "demo@mergington.edu",
  "password": "demo123"
}
```

**Response (200 OK):**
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

**Response (401 Unauthorized):**
```json
{
  "detail": "Invalid email or password"
}
```

## Testing

Run tests with:
```bash
cd src
pytest test_auth.py -v
```

### Test Cases

1. **test_login_success** - Successful login with valid credentials
2. **test_login_invalid_email** - Login attempt with non-existent email
3. **test_login_wrong_password** - Login attempt with wrong password
4. **test_login_demo_user** - Login with pre-created demo user
5. **test_token_format** - Verify token is valid JWT format

## Demo User

For testing purposes, a demo user is automatically created:

- **Email**: demo@mergington.edu
- **Password**: demo123
- **Role**: student

## File Structure

```
src/
├── app.py              # Main FastAPI application
├── auth.py             # JWT token utilities
├── database.py         # User database and password hashing
├── models.py           # Pydantic models
└── test_auth.py        # Authentication tests

data/
└── users.json          # User database (created at runtime)
```

## Security Considerations

1. **Password Hashing**: Uses bcrypt with automatic salt generation
2. **Secret Key**: Should be set via environment variable `SECRET_KEY`
3. **Token Expiration**: Tokens expire after 30 minutes (configurable)
4. **HTTP Only**: Tokens should be stored in HTTP-only cookies in production
5. **HTTPS**: Should always be used in production

## Environment Variables

```bash
# Set a secure secret key (default: "your-secret-key-change-in-production")
export SECRET_KEY="your-very-secret-key-here"
```

## Usage in Frontend

After receiving the token from login, include it in subsequent requests:

```javascript
// Login
const response = await fetch('/auth/login', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    email: 'demo@mergington.edu',
    password: 'demo123'
  })
});

const data = await response.json();
const token = data.access_token;

// Use token in authenticated requests
const authenticatedResponse = await fetch('/protected-endpoint', {
  headers: {
    'Authorization': `Bearer ${token}`
  }
});
```

## Next Steps (Future Implementation)

1. **Issue #8**: Implement route protection middleware
2. **Issue #10**: User registration endpoint (POST /auth/signup)
3. **Issue #13**: Role-based access control enforcement
4. **Token Refresh**: Add endpoint to refresh expired tokens
5. **Password Reset**: Add password reset flow
6. **Multi-factor Authentication**: Add optional 2FA

## Related Issues

- **#9**: User Login System with JWT Authentication (THIS ISSUE)
- **#8**: Protected Routes and Endpoints
- **#10**: User Registration/Signup System
- **#12**: Role-Based Access Control (RBAC) System

## References

- [JWT.io](https://jwt.io/) - JWT standard documentation
- [FastAPI Security](https://fastapi.tiangolo.com/tutorial/security/) - FastAPI security guide
- [Passlib](https://passlib.readthedocs.io/) - Password hashing library
- [PyJWT](https://pyjwt.readthedocs.io/) - Python JWT implementation
