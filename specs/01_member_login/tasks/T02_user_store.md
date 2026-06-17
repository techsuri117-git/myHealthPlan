# T02 — In-Memory User Store

## Purpose
Create a simple hardcoded user store — a Python dict.
No database, no AWS, no setup needed. Just Python.

## Depends On
T01 (scaffold)

## Feature Scenarios Enabled
- Scenario 1: Successful login (user must exist)
- Scenario 2: Wrong password is rejected (same user)

## File to Create

### `src/auth/users.py`

```python
from src.auth.password_utils import hash_password

# Hardcoded users for learning purposes.
# Key = email, Value = dict with user details.
USERS = {
    "jane@example.com": {
        "email": "jane@example.com",
        "password_hash": hash_password("secret"),
        "full_name": "Jane Doe",
        "member_id": "member-001",
    }
}

def get_user(email: str) -> dict | None:
    """Return the user dict for the given email, or None if not found."""
    return USERS.get(email)
```

Note: `get_user` depends on `password_utils` being created first (T03).
The agent must create T03 before T02, or create both in the same step.

## Acceptance Criteria
- [ ] `get_user("jane@example.com")` returns a dict with keys: `email`, `password_hash`, `full_name`, `member_id`.
- [ ] `get_user("unknown@example.com")` returns `None`.
- [ ] No passwords are stored in plaintext.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T02_user_store.md` for requirements.
> Create `src/auth/users.py`.
> This file imports from `src/auth/password_utils.py` — make sure T03 is done first.
> Do not create any other files.
