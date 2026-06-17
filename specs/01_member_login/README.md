# Spec: Feature 01 — Member Login

## How to Use These Specs With an Agent

Each task file is a self-contained prompt you give to a code-generation agent.
The agent reads it and generates exactly that piece of code.

### Step 1 — Give the agent the skill doc first (always)
```
Read specs/01_member_login/skill.md — this is your context for all tasks.
```

### Step 2 — Run tasks in dependency order

```
T01 (scaffold)
  │
  ├── T03 (password utils)   ← no deps, run first
  │     │
  │     └── T02 (user store) ← depends on T03
  │
  ├── T04 (jwt utils)        ← no deps
  ├── T05 (schemas)          ← no deps
  │
  └── T06 (login endpoint)   ← depends on T02, T03, T04, T05
        │
        └── T07 (auth middleware)
              │
              └── T08 (protected route)
                    │
                    └── T09 (bdd tests)
```

### Step 3 — Verify
```bash
pip install -r requirements.txt
pytest tests/ -v        # all 3 scenarios must pass
uvicorn src.main:app --reload   # run locally and test in browser
```

## Task Summary

| Task | File Created                    | Scenarios |
|------|---------------------------------|-----------|
| T01  | Scaffold + requirements.txt     | prereq    |
| T02  | src/auth/users.py               | 1, 2      |
| T03  | src/auth/password_utils.py      | 1, 2      |
| T04  | src/auth/jwt_utils.py           | 1, 3      |
| T05  | src/auth/schemas.py             | all       |
| T06  | src/auth/service.py + router.py | 1, 2      |
| T07  | src/auth/dependencies.py        | 3         |
| T08  | src/claims/router.py (stub)     | 3         |
| T09  | tests/ (BDD tests)              | 1, 2, 3   |

## Source Feature Spec
`features/01_member_login.feature`

## No AWS Needed
Everything runs locally. No DynamoDB, no Lambda, no AWS account required.
