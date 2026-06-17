# Skill: Submit Claim — Agent Context

## What You Are Building
A claim submission API — members can POST a new claim and GET their existing claims.
This builds on Feature 01 (login) — all endpoints require a JWT token.

## Source of Truth
- Feature spec: `features/02_submit_claim_webform.feature`
- Do NOT add endpoints or fields not covered by the spec.

## Tech Stack
| Concern          | Tool                              |
|-----------------|-----------------------------------|
| API framework   | FastAPI (already set up)          |
| Validation      | Pydantic v2                       |
| Storage         | JSON file (data/claims.json)      |
| Auth            | JWT via existing get_current_user |
| Tests           | pytest + pytest-bdd               |

## Project Layout — New Files to Create
```
src/
  claims/
    schemas.py      ← Pydantic models for claim request/response
    repo.py         ← read/write claims.json
    service.py      ← business logic (create, list)
    router.py       ← REPLACE the existing stub with real endpoints
data/
  claims.json       ← starts as empty list []
```

## Existing Files to Update
- `src/claims/router.py` — replace stub GET /claims, add POST /claims

## Claim Data Shape
```python
{
  "claim_id":       "CLM-<8-char-uuid>",   # generated on creation
  "member_id":      "jane@example.com",     # from JWT token sub field
  "claim_type":     "Medical",              # from request
  "date_of_service":"2026-05-20",           # from request (YYYY-MM-DD string)
  "provider_name":  "Dr. Sarah Williams",   # from request
  "billed_amount":  250.00,                 # from request
  "status":         "Pending Review",       # always set on creation
  "submitted_at":   "2026-06-14T10:00:00"  # UTC ISO-8601, set on creation
}
```

## Coding Conventions
- All existing Feature 01 conventions apply (type hints, logging, Depends, etc.)
- The JSON file path must be read from env var `CLAIMS_FILE` (default: `data/claims.json`).
- Use file locking when writing to avoid corruption (use `filelock` library).
- GET /claims must return only the claims belonging to the logged-in member.
- claim_id format: `"CLM-" + uuid4().hex[:8].upper()`

## What the Agent Must NOT Do
- Do not use DynamoDB, SQLAlchemy, or any database.
- Do not change any Feature 01 files except `src/claims/router.py`.
- Do not add claim update or delete endpoints — not in the spec.
- Do not return other members' claims.
