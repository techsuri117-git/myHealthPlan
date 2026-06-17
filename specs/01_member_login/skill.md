# Skill: Member Login — Agent Context

## What You Are Building
A simple member login API for a health insurance learning project.
This is Feature 01 of the myHealthPlan platform.

## Goal
Keep it simple. The purpose is to learn FastAPI, JWT, LangGraph, LangSmith,
and the Claude Agent SDK — not to build production infrastructure.

## Source of Truth
- Feature spec: `features/01_member_login.feature`
- Every task must trace back to a Scenario in that file.
- Do NOT add endpoints, fields, or behaviors not covered by the spec.

## Tech Stack
| Concern          | Library               |
|-----------------|-----------------------|
| API framework   | FastAPI               |
| JWT tokens      | python-jose[cryptography] |
| Password hashing| hashlib (built-in Python) |
| User storage    | Python dict (in-memory, hardcoded) |
| Tests           | pytest + pytest-bdd   |
| Run locally     | uvicorn               |

## Project Layout You Must Follow
```
src/
  auth/
    __init__.py
    router.py        ← FastAPI route definitions
    service.py       ← business logic
    schemas.py       ← Pydantic request/response models
    jwt_utils.py     ← token create/verify helpers
    password_utils.py← hashlib helpers
    users.py         ← hardcoded in-memory user store
  main.py            ← FastAPI app + router registration
tests/
  features/
    member_login.feature  ← copy of spec
  step_defs/
    test_login_steps.py
  conftest.py
```

## Coding Conventions
- Use Pydantic v2 models for all request and response bodies.
- Raise `HTTPException` with correct HTTP status codes (200, 401).
- Use dependency injection (`Depends`) for auth middleware.
- All functions must have type hints.
- No print() statements — use Python `logging` module.

## Environment Variables the Code Expects
```
JWT_SECRET=my-simple-secret
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
```

## What the Agent Must NOT Do
- Do not use DynamoDB, SQLAlchemy, or any database.
- Do not use bcrypt or passlib — use Python's built-in hashlib.
- Do not add registration, password reset, or any endpoints not in the spec.
- Do not use Flask or Django.
- Do not write code not required by a task file.
