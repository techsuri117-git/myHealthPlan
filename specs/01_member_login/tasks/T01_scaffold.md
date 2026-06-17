# T01 — Project Scaffold

## Purpose
Create the folder structure and dependency file so all other tasks have a home.

## Depends On
None — this is always first.

## Feature Scenarios Enabled
All (prerequisite)

## Files to Create

### `requirements.txt`
```
fastapi==0.111.0
python-jose[cryptography]==3.3.0
uvicorn==0.29.0
pydantic[email]==2.7.0
pytest==8.2.0
pytest-bdd==7.1.2
httpx==0.27.0
python-dotenv==1.0.1
```

### Empty `__init__.py` files
Create (empty) `__init__.py` in every package:
- `src/__init__.py`
- `src/auth/__init__.py`
- `tests/__init__.py`
- `tests/step_defs/__init__.py`

### `src/main.py` (starter)
```python
from fastapi import FastAPI

app = FastAPI(title="myHealthPlan API", version="1.0.0")

# Routers registered in later tasks
```

### `.env`
```
JWT_SECRET=my-simple-secret
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
```

## Acceptance Criteria
- [ ] Running `pip install -r requirements.txt` succeeds.
- [ ] `python -c "from src.main import app"` runs without error.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Create all files listed in T01. Do not add any logic beyond what is listed.
> After creating files, output the directory tree so the human can verify.
