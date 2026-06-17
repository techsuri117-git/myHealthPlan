# T07 — Auth Middleware (FastAPI Dependency)

## Purpose
A reusable FastAPI dependency that checks the Bearer token on every
protected request. This is what makes Scenario 3 work.

## Depends On
T04 (jwt utils)

## Feature Scenarios Enabled
- Scenario 3: Protected routes require a token → 401 if missing or invalid

## File to Create

### `src/auth/dependencies.py`

```python
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError
from src.auth.jwt_utils import decode_access_token

_bearer = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(_bearer),
) -> dict:
    """
    FastAPI dependency.
    Reads the Bearer token from the Authorization header.
    Returns the token payload if valid.
    Raises HTTP 401 if token is missing or invalid.
    """
    ...
```

Rules:
- Use `HTTPBearer()` — do not parse the header manually.
- On `JWTError`, raise `HTTPException(status_code=401, detail="Not authenticated")`.
- The detail must be exactly `"Not authenticated"` to match the feature spec.
- No database calls in this function.

## Acceptance Criteria
- [ ] A protected route returns HTTP 401 with no token.
- [ ] A protected route returns HTTP 200 with a valid token.
- [ ] The 401 body is `{ "detail": "Not authenticated" }`.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T07_auth_middleware.md` for requirements.
> Create `src/auth/dependencies.py`.
> The error detail must exactly match `"Not authenticated"`.
> Do not modify any other files.
