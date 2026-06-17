# T07 — CORS Middleware (FastAPI Backend Update)

## Purpose
Allow the React app (running on port 5173) to call the FastAPI backend
(running on port 8000). Without this, the browser blocks the request.

## Depends On
None (backend change, independent of React tasks)

## Feature Scenarios Enabled
All (without CORS, no API calls work from the browser)

## What is CORS?
When a browser makes a request from one URL (localhost:5173) to a different
URL (localhost:8000), it first asks: "Is this server OK with requests from
that other URL?" FastAPI must reply "yes" — that is what this task does.

## File to Modify

### `src/main.py`
Add CORS middleware. The full updated file:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.auth.router import router as auth_router
from src.claims.router import router as claims_router

app = FastAPI(title="myHealthPlan API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React dev server
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(claims_router)
```

Rules:
- Only allow `http://localhost:5173` — not `"*"` (wildcard is too permissive).
- Do not change any other part of main.py.

## Acceptance Criteria
- [ ] `POST http://localhost:8000/auth/login` from the React app (port 5173) succeeds without CORS error.
- [ ] Browser DevTools Network tab shows no CORS errors.

## Agent Prompt
> Read `specs/07_react_login/skill.md` for project conventions.
> Update `src/main.py` to add CORSMiddleware exactly as shown above.
> Output the complete updated file — do not truncate.
> Do not modify any other files.
