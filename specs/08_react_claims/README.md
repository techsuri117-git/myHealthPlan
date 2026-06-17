# Spec: Feature 08 — React Claim Form

## What Gets Built
Adds claim submission and viewing to the existing React app.

```
ClaimsPage (after login)
  ├── ClaimForm   → POST /claims → shows new claim ID
  └── ClaimsList  → GET  /claims → table of submitted claims
```

## Task Dependency Order

```
T01 (claimsService)
  │
  ├── T02 (ClaimForm)    ← depends on T01
  ├── T03 (ClaimsList)   ← depends on T01
  │
  └── T04 (ClaimsPage + CSS)  ← depends on T02, T03
```

## Task Summary

| Task | Files Created / Modified              | What it does |
|------|---------------------------------------|-------------|
| T01  | src/services/claimsService.js         | API calls   |
| T02  | src/components/ClaimForm.jsx          | Submit form |
| T03  | src/components/ClaimsList.jsx         | Claims table |
| T04  | src/components/ClaimsPage.jsx + App.css | Container + styles |

## Run the Pipeline
```bash
python run_pipeline_react_claims.py
```

## Run the App After Pipeline
```bash
# Terminal 1
uvicorn src.main:app --reload

# Terminal 2
cd frontend && npm run dev
```

Open http://localhost:5173 → login → fill in claim form → submit → see claim in list.
