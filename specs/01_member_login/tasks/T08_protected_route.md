# T08 — Protected Route  GET /claims (Stub)

## Purpose
Add a minimal `/claims` endpoint protected by the auth middleware.
This is a stub — real claims logic comes in Feature 02.

## Depends On
T07 (auth middleware)

## Feature Scenarios Enabled
- Scenario 3: Protected routes require a token

## Files to Create / Modify

### `src/claims/__init__.py`
Empty file.

### `src/claims/router.py`

```python
from fastapi import APIRouter, Depends
from src.auth.dependencies import get_current_user

router = APIRouter(prefix="/claims", tags=["claims"])

@router.get("")
def list_claims(current_user: dict = Depends(get_current_user)):
    """
    GET /claims — protected route.
    Returns a stub message for now.
    Real implementation comes in Feature 02.
    """
    return {"message": "claims coming soon", "user": current_user.get("sub")}
```

### Update `src/main.py`
Register the claims router:
```python
from src.claims.router import router as claims_router
app.include_router(claims_router)
```

## Acceptance Criteria
- [ ] `GET /claims` with no token returns HTTP 401 and `"Not authenticated"`.
- [ ] `GET /claims` with a valid token returns HTTP 200.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T08_protected_route.md` for requirements.
> Create `src/claims/__init__.py`, `src/claims/router.py`, and update `src/main.py`.
> Do not add any real claims logic — stub only.
