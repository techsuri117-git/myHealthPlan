# T01 — Claim Pydantic Schemas

## Purpose
Define the data shapes for claim submission requests and responses.
FastAPI uses these to validate inputs and format outputs automatically.

## Depends On
None — no dependencies.

## Feature Scenarios Enabled
- Scenario 1: Valid claim submission (ClaimRequest + ClaimResponse)
- Scenario 2: Missing fields rejected (Pydantic raises 422 automatically)

## File to Create

### `src/claims/schemas.py`

```python
from pydantic import BaseModel
from typing import Optional

class ClaimRequest(BaseModel):
    """Body sent by the member when submitting a claim."""
    claim_type: str
    date_of_service: str        # YYYY-MM-DD format
    provider_name: str
    billed_amount: float

class ClaimResponse(BaseModel):
    """A single claim returned by the API."""
    claim_id: str
    member_id: str
    claim_type: str
    date_of_service: str
    provider_name: str
    billed_amount: float
    status: str
    submitted_at: str

class ClaimsListResponse(BaseModel):
    """Response for GET /claims — list of claims."""
    claims: list[ClaimResponse]
    total: int
```

Rules:
- `date_of_service` is a plain string — no date parsing needed, keep it simple.
- `billed_amount` is a float — allows values like 250.00.
- Do not add optional fields — every field in ClaimRequest is required.

## Acceptance Criteria
- [ ] `ClaimRequest(claim_type="Medical", date_of_service="2026-05-20", provider_name="Dr. Smith", billed_amount=250.00)` constructs without error.
- [ ] `ClaimRequest(claim_type="Medical", billed_amount=250.00)` raises `ValidationError` (missing fields).
- [ ] `ClaimsListResponse(claims=[], total=0)` constructs without error.

## Agent Prompt
> Read `specs/02_submit_claim/skill.md` for project conventions.
> Create `src/claims/schemas.py` with the three models above.
> Add `if __name__ == "__main__":` assertions for all three acceptance criteria.
> Do not modify any other files.
