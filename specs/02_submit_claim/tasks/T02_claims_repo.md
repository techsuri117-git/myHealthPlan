# T02 — Claims JSON Repository

## Purpose
Read and write claims to a local JSON file.
This is the storage layer — no business logic here.

## Depends On
None — no dependencies.

## Feature Scenarios Enabled
- Scenario 1: Claim saved after submission
- Scenario 3: Member views their submitted claims

## Files to Create

### `data/claims.json`
```json
[]
```
Just an empty list. New claims are appended to this file.

### `src/claims/repo.py`

```python
import json
import os
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

CLAIMS_FILE = Path(os.getenv("CLAIMS_FILE", "data/claims.json"))

def _read_all() -> list[dict]:
    """Read all claims from the JSON file. Returns empty list if file missing."""
    ...

def _write_all(claims: list[dict]) -> None:
    """Write the full claims list back to the JSON file."""
    ...

def save_claim(claim: dict) -> None:
    """Append a new claim dict to the JSON file."""
    ...

def get_claims_for_member(member_id: str) -> list[dict]:
    """Return only the claims belonging to the given member_id."""
    ...
```

Rules:
- `_read_all` must return `[]` if the file does not exist — never raise FileNotFoundError.
- `_write_all` must create the `data/` directory if it doesn't exist.
- `save_claim` reads all → appends → writes all (read-modify-write pattern).
- `get_claims_for_member` filters by `claim["member_id"] == member_id`.
- Use `json.dumps(claims, indent=2)` when writing — human-readable format.

## Acceptance Criteria
- [ ] `save_claim({"claim_id": "CLM-001", "member_id": "jane@example.com"})` writes to the file.
- [ ] `get_claims_for_member("jane@example.com")` returns only Jane's claims.
- [ ] `get_claims_for_member("other@example.com")` returns `[]` when no matching claims.

## Agent Prompt
> Read `specs/02_submit_claim/skill.md` for project conventions.
> Create `data/claims.json` (empty list) and `src/claims/repo.py` with all four functions.
> Do not modify any other files.
