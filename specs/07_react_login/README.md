# Spec: Feature 07 — React Login Page

## What Gets Built
A simple React frontend that connects to the FastAPI login backend.

```
Browser (React)                FastAPI Backend
───────────────                ──────────────
LoginForm.jsx   → POST /auth/login → returns JWT token
ClaimsPage.jsx  → GET  /claims     → returns stub data
```

## Task Dependency Order

```
T01 (scaffold)
  │
  ├── T02 (token storage)   ← no deps
  ├── T03 (auth service)    ← no deps
  │
  ├── T04 (login form)      ← depends on T02, T03
  ├── T05 (claims page)     ← depends on T02
  │
  └── T06 (app + css)       ← depends on T04, T05
        │
        └── T07 (CORS)      ← backend change, independent but last
```

## Task Summary

| Task | Files Created / Modified               | Scenarios |
|------|----------------------------------------|-----------|
| T01  | frontend/ scaffold                     | prereq    |
| T02  | src/utils/tokenStorage.js              | 2, 4      |
| T03  | src/services/authService.js            | 2, 3      |
| T04  | src/components/LoginForm.jsx           | 1, 2, 3   |
| T05  | src/components/ClaimsPage.jsx          | 2, 4      |
| T06  | src/App.jsx + src/App.css              | all       |
| T07  | src/main.py (CORS middleware)          | all       |

## How to Run After Pipeline

```bash
# Terminal 1 — FastAPI backend
cd /Users/suri/ai/projects/myHealthPlan
uvicorn src.main:app --reload

# Terminal 2 — React frontend
cd /Users/suri/ai/projects/myHealthPlan/frontend
npm install
npm run dev
```

Then open: http://localhost:5173

## Run the Pipeline
```bash
cd /Users/suri/ai/projects/myHealthPlan
python run_pipeline_react.py
```
