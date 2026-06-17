# T04 — Claims Router (POST + GET endpoints)

## Purpose
Replace the existing GET /claims stub with a real implementation
and add the POST /claims endpoint for claim submission.

## Depends On
T01 (schemas), T03 (service)

## Feature Scenarios Enabled
- Scenario 1: POST /claims with valid data → 201 + claim_id
- Scenario 2: POST /claims with missing fields → 422 (automatic from Pydantic)
- Scenario 3: GET /claims → list of member's claims

## File to Modify

### `src/claims/router.py` (REPLACE entire file)

```python
import logging
from fastapi import APIRouter, Depends
from src.auth.dependencies import get_current_user
from src.claims.schemas import ClaimRequest, ClaimResponse, ClaimsListResponse
from src.claims.service import create_claim, list_claims

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/claims", tags=["claims"])

@router.post("", response_model=ClaimResponse, status_code=201)
def submit_claim(
    body: ClaimRequest,
    current_user: dict = Depends(get_current_user),
):
    """
    POST /claims
    Submit a new claim. Requires a valid JWT token.
    Returns 201 with the created claim including claim_id and status.
    """
    member_id = current_user["sub"]
    ...

@router.get("", response_model=ClaimsListResponse)
def get_claims(
    current_user: dict = Depends(get_current_user),
):
    """
    GET /claims
    Return all claims for the logged-in member.
    """
    member_id = current_user["sub"]
    ...
```

Rules:
- POST /claims must return status code 201 (created), not 200.
- Both endpoints require `Depends(get_current_user)` — no unauthenticated access.
- Extract `member_id` from `current_user["sub"]` — this is the email set in the JWT.
- Scenario 2 (missing fields) is handled automatically by FastAPI/Pydantic — no extra code needed.

## Acceptance Criteria
- [ ] `POST /claims` with valid body and JWT returns HTTP 201 and a `claim_id`.
- [ ] `POST /claims` without `date_of_service` returns HTTP 422.
- [ ] `POST /claims` without JWT returns HTTP 401.
- [ ] `GET /claims` with valid JWT returns `{ "claims": [...], "total": N }`.

## Agent Prompt
> Read `specs/02_submit_claim/skill.md` for project conventions.
> Replace the entire contents of `src/claims/router.py` with the implementation above.
> Fill in both endpoint function bodies.
> Do not modify any other files.
