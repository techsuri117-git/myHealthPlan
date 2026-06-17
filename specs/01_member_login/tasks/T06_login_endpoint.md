# T06 — Login Endpoint  POST /auth/login

## Purpose
The core login logic: look up the user, check password, return a JWT.
This satisfies Scenarios 1 and 2.

## Depends On
T02 (user store), T03 (password utils), T04 (jwt utils), T05 (schemas)

## Feature Scenarios Enabled
- Scenario 1: Successful login → 200 + access_token
- Scenario 2: Wrong password → 401 + "Invalid credentials"

## Files to Create / Modify

### `src/auth/service.py`
Business logic — no FastAPI code here:

```python
from src.auth.users import get_user
from src.auth.password_utils import verify_password
from src.auth.jwt_utils import create_access_token

def login(email: str, password: str) -> str:
    """
    Check credentials and return a JWT token.
    Raises ValueError("Invalid credentials") if login fails.
    Same error message whether user not found OR wrong password.
    """
    ...
```

### `src/auth/router.py`
FastAPI router:

```python
from fastapi import APIRouter, HTTPException
from src.auth.schemas import LoginRequest, TokenResponse
from src.auth.service import login

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
def login_endpoint(body: LoginRequest):
    """POST /auth/login — returns a JWT token on success."""
    ...
```

### Update `src/main.py`
Register the auth router:
```python
from src.auth.router import router as auth_router
app.include_router(auth_router)
```

Rules:
- `service.py` raises `ValueError` → `router.py` catches it → returns `HTTPException(401)`.
- Keep the three layers separate: users.py (data) → service.py (logic) → router.py (HTTP).
- No DynamoDB or bcrypt code anywhere.

## Acceptance Criteria
- [ ] `POST /auth/login` with correct credentials returns HTTP 200 and `access_token`.
- [ ] `POST /auth/login` with wrong password returns HTTP 401 and `"Invalid credentials"`.
- [ ] `POST /auth/login` with unknown email returns the same HTTP 401 message.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T06_login_endpoint.md` for requirements.
> Create `src/auth/service.py`, `src/auth/router.py`, and update `src/main.py`.
> Keep data / logic / HTTP layers strictly separated.
> Do not modify any other files.
