# T03 — Password Utilities

## Purpose
Simple password hashing using Python's built-in `hashlib`.
No external libraries needed — just Python.

## Depends On
T01 (scaffold)

## Feature Scenarios Enabled
- Scenario 1: Successful login (verify correct password)
- Scenario 2: Wrong password is rejected (verify wrong password returns False)

## File to Create

### `src/auth/password_utils.py`

```python
import hashlib

def hash_password(plain: str) -> str:
    """Return a SHA-256 hash of the plain text password."""
    ...

def verify_password(plain: str, hashed: str) -> bool:
    """Return True if plain matches the hash, False otherwise."""
    ...
```

Rules:
- Use `hashlib.sha256` — one line each function.
- `verify_password` must never raise an exception — return False on any error.
- Both functions are pure — no I/O, no side effects.

## Acceptance Criteria
- [ ] `hash_password("secret")` returns a 64-character hex string.
- [ ] `verify_password("secret", hash_password("secret"))` returns `True`.
- [ ] `verify_password("wrong", hash_password("secret"))` returns `False`.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `specs/01_member_login/tasks/T03_password_utils.md` for requirements.
> Create `src/auth/password_utils.py` with the two functions.
> Add `if __name__ == "__main__":` assertions proving all three acceptance criteria.
> Do not modify any other files.
