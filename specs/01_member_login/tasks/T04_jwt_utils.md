# T04 — JWT Utilities

## Purpose
Create and verify JSON Web Tokens used as access tokens after login.
This is how the API knows who you are on every request after login.

## Depends On
T01 (scaffold)

## Feature Scenarios Enabled
- Scenario 1: Successful login (token returned in response)
- Scenario 3: Protected routes require a token (token verified on each request)

## File to Create

### `src/auth/jwt_utils.py`

```python
import os
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

SECRET_KEY  = os.getenv("JWT_SECRET", "my-simple-secret")
ALGORITHM   = os.getenv("JWT_ALGORITHM", "HS256")
EXPIRE_MINS = int(os.getenv("JWT_EXPIRE_MINUTES", "60"))

def create_access_token(data: dict) -> str:
    """
    Encode data into a signed JWT.
    Automatically adds an exp (expiry) claim.
    """
    ...

def decode_access_token(token: str) -> dict:
    """
    Verify and decode a JWT.
    Returns the payload dict on success.
    Raises JWTError if the token is invalid or expired.
    """
    ...
```

Rules:
- `exp` must use UTC timezone.
- Never log the token or secret key.
- Do not catch `JWTError` here — let callers handle it.

## Acceptance Criteria
- [ ] A token created with `create_access_token({"sub": "jane@example.com"})` decodes back correctly.
- [ ] Decoding a tampered token raises `JWTError`.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T04_jwt_utils.md` for requirements.
> Create `src/auth/jwt_utils.py` with the two functions.
> Add `if __name__ == "__main__":` block with assertions for both acceptance criteria.
> Do not modify any other files.
