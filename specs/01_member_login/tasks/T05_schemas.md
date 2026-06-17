# T05 — Pydantic Schemas

## Purpose
Define the shape of request and response data.
FastAPI uses these to automatically validate inputs and format outputs.

## Depends On
T01 (scaffold)

## Feature Scenarios Enabled
All (every endpoint uses these models)

## File to Create

### `src/auth/schemas.py`

```python
from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    """Body sent by the user when logging in."""
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    """Response returned after a successful login."""
    access_token: str
    token_type: str = "bearer"
```

Rules:
- Use `EmailStr` so FastAPI auto-validates email format.
- `token_type` must default to `"bearer"`.
- Do not add extra fields.

## Acceptance Criteria
- [ ] `LoginRequest(email="jane@example.com", password="secret")` works.
- [ ] `LoginRequest(email="not-an-email", password="x")` raises `ValidationError`.
- [ ] `TokenResponse(access_token="abc")` has `token_type == "bearer"`.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T05_schemas.md` for requirements.
> Create `src/auth/schemas.py` with the two models.
> Add `if __name__ == "__main__":` assertions for all three acceptance criteria.
> Do not modify any other files.
