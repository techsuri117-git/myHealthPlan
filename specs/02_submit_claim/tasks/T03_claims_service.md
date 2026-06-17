# T03 — Claims Service (Business Logic)

## Purpose
Business logic for creating and listing claims.
No FastAPI imports here — pure Python functions.

## Depends On
T01 (schemas), T02 (repo)

## Feature Scenarios Enabled
- Scenario 1: Valid claim → saved with claim_id and status
- Scenario 3: Member views their claims

## File to Create

### `src/claims/service.py`

```python
import logging
from datetime import datetime, timezone
from uuid import uuid4
from src.claims.schemas import ClaimRequest, ClaimResponse
from src.claims.repo import save_claim, get_claims_for_member

logger = logging.getLogger(__name__)

def create_claim(request: ClaimRequest, member_id: str) -> ClaimResponse:
    """
    Create a new claim and save it to storage.

    Steps:
    1. Generate claim_id: "CLM-" + uuid4().hex[:8].upper()
    2. Set status = "Pending Review"
    3. Set submitted_at = current UTC time as ISO-8601 string
    4. Set member_id from the JWT token (passed as parameter)
    5. Save to repo
    6. Return as ClaimResponse
    """
    ...

def list_claims(member_id: str) -> list[ClaimResponse]:
    """
    Return all claims for the given member as ClaimResponse objects.
    """
    ...
```

Rules:
- `create_claim` must never call FastAPI or raise HTTPException.
- `submitted_at` must use UTC timezone.
- `claim_id` format must be exactly `"CLM-" + uuid4().hex[:8].upper()` — e.g. `"CLM-A1B2C3D4"`.

## Acceptance Criteria
- [ ] `create_claim(request, "jane@example.com")` returns a `ClaimResponse` with `status="Pending Review"`.
- [ ] The returned `claim_id` starts with `"CLM-"`.
- [ ] `list_claims("jane@example.com")` returns a list of `ClaimResponse` objects.

## Agent Prompt
> Read `specs/02_submit_claim/skill.md` for project conventions.
> Create `src/claims/service.py` with both functions fully implemented.
> Do not modify any other files.
