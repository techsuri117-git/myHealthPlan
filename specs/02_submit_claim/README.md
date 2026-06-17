# Spec: Feature 02 — Submit Claim (Web Form)

## What Gets Built
A claim submission API — protected endpoints that let logged-in members
submit and view claims stored in a local JSON file.

## Task Dependency Order

```
T01 (schemas)
T02 (repo)
     │
     └── T03 (service)  ← depends on T01, T02
           │
           └── T04 (router)  ← depends on T01, T03
                 │
                 └── T05 (bdd tests)  ← depends on all
```

## Task Summary

| Task | Files Created / Modified     | Scenarios |
|------|------------------------------|-----------|
| T01  | src/claims/schemas.py        | 1, 2      |
| T02  | src/claims/repo.py + data/claims.json | 1, 3 |
| T03  | src/claims/service.py        | 1, 3      |
| T04  | src/claims/router.py (replace stub) | 1, 2, 3 |
| T05  | tests/ BDD tests             | 1, 2, 3   |

## Run the Pipeline
```bash
cd /Users/suri/ai/projects/myHealthPlan
python run_pipeline_claims.py
```

## Verify
```bash
pytest tests/step_defs/test_claim_steps.py -v
uvicorn src.main:app --reload
# Test at http://localhost:8000/docs
```

## Source Feature Spec
`features/02_submit_claim_webform.feature`

## Storage
Claims are saved to `data/claims.json` — a plain JSON file, no database needed.
