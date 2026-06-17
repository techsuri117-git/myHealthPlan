# T01 — Tool Functions

## Purpose
Three plain Python functions that the Claude agent can call as tools.
These are the actual "work" — no LLM, no async, just data lookup logic.

## Depends On
Nothing (standalone functions)

## Feature Scenarios Enabled
All scenarios — every agent response goes through at least one tool call.

## File to Create

### `src/tools_agent/__init__.py`
Empty file.

### `src/tools_agent/tools.py`

```python
import json
import logging
import os
from pathlib import Path

logger = logging.getLogger(__name__)

CLAIMS_FILE = Path(os.getenv("CLAIMS_FILE", "data/claims.json"))

# ── Mock data ─────────────────────────────────────────────────────────────────

_PROVIDERS = [
    {"name": "Dr. Sarah Williams",    "specialty": "Cardiology",     "location": "Austin TX",  "npi": "1234567890", "network": "in-network"},
    {"name": "Cedar Park Family Clinic", "specialty": "Primary Care", "location": "Cedar Park TX", "npi": "2345678901", "network": "in-network"},
    {"name": "Dell Children's Medical", "specialty": "Pediatrics",   "location": "Austin TX",  "npi": "3456789012", "network": "in-network"},
    {"name": "Austin Dermatology Group","specialty": "Dermatology",  "location": "Austin TX",  "npi": "4567890123", "network": "in-network"},
    {"name": "Texas Orthopedic Center", "specialty": "Orthopedics",  "location": "Round Rock TX","npi":"5678901234","network": "out-of-network"},
]

_COVERAGE = {
    "primary care":      {"covered": True,  "copay": 20,   "deductible_applies": False, "coverage_pct": 100},
    "specialist":        {"covered": True,  "copay": 40,   "deductible_applies": True,  "coverage_pct": 80},
    "emergency":         {"covered": True,  "copay": 150,  "deductible_applies": True,  "coverage_pct": 80},
    "urgent care":       {"covered": True,  "copay": 50,   "deductible_applies": False, "coverage_pct": 100},
    "preventive care":   {"covered": True,  "copay": 0,    "deductible_applies": False, "coverage_pct": 100},
    "mental health":     {"covered": True,  "copay": 20,   "deductible_applies": False, "coverage_pct": 100},
    "physical therapy":  {"covered": True,  "copay": 40,   "deductible_applies": True,  "coverage_pct": 80},
    "dental":            {"covered": False, "copay": None, "deductible_applies": None,  "coverage_pct": None},
    "vision":            {"covered": False, "copay": None, "deductible_applies": None,  "coverage_pct": None},
    "pharmacy":          {"covered": True,  "copay": 10,   "deductible_applies": False, "coverage_pct": 100},
}


# ── Tool 1 ────────────────────────────────────────────────────────────────────

def check_claim_status(claim_id: str, member_id: str) -> dict:
    """
    Look up a claim by ID and member ID in data/claims.json.
    Returns claim details or a not-found message.

    Args:
        claim_id:  The claim ID (e.g. "CLM-FE7D8B3C")
        member_id: The member's email address

    Returns:
        dict with claim details, or {"found": False, "message": "..."}
    """
    if not CLAIMS_FILE.exists():
        logger.warning("Claims file not found: %s", CLAIMS_FILE)
        return {"found": False, "message": "Claims data unavailable."}

    try:
        claims = json.loads(CLAIMS_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        logger.error("Failed to read claims file: %s", exc)
        return {"found": False, "message": "Could not read claims data."}

    for claim in claims:
        if claim.get("claim_id") == claim_id and claim.get("member_id") == member_id:
            logger.info("Found claim %s for member %s", claim_id, member_id)
            return {"found": True, **claim}

    logger.info("Claim %s not found for member %s", claim_id, member_id)
    return {
        "found": False,
        "message": f"No claim with ID '{claim_id}' found for your account.",
    }


# ── Tool 2 ────────────────────────────────────────────────────────────────────

def search_providers(specialty: str, location: str) -> dict:
    """
    Search for in-network providers by specialty and location (mock data).

    Args:
        specialty: e.g. "Cardiology", "Primary Care", "Pediatrics"
        location:  e.g. "Austin TX", "Cedar Park TX"

    Returns:
        dict with list of matching providers
    """
    specialty_lower = specialty.lower()
    location_lower  = location.lower()

    matches = [
        p for p in _PROVIDERS
        if specialty_lower in p["specialty"].lower()
        or location_lower in p["location"].lower()
    ]

    logger.info("Provider search '%s' in '%s' → %d result(s)", specialty, location, len(matches))
    return {
        "query":     {"specialty": specialty, "location": location},
        "count":     len(matches),
        "providers": matches,
    }


# ── Tool 3 ────────────────────────────────────────────────────────────────────

def check_coverage(service_type: str) -> dict:
    """
    Check if a service type is covered and what cost-sharing applies (mock data).

    Args:
        service_type: e.g. "physical therapy", "emergency", "dental"

    Returns:
        dict with coverage details (copay, deductible, coverage percentage)
    """
    key = service_type.lower().strip()

    # Exact match first
    if key in _COVERAGE:
        info = _COVERAGE[key]
        logger.info("Coverage check '%s' → covered=%s", service_type, info["covered"])
        return {"service_type": service_type, **info}

    # Partial match
    for category, info in _COVERAGE.items():
        if category in key or key in category:
            logger.info("Coverage check '%s' → matched category '%s'", service_type, category)
            return {"service_type": service_type, "matched_category": category, **info}

    logger.info("Coverage check '%s' → no match found", service_type)
    return {
        "service_type": service_type,
        "covered": None,
        "message": f"No coverage rule found for '{service_type}'. Contact member services.",
    }
```

## Acceptance Criteria
- [ ] `from src.tools_agent.tools import check_claim_status, search_providers, check_coverage` imports without error.
- [ ] `check_claim_status("CLM-FAKE", "anyone@example.com")` returns `{"found": False, ...}`.
- [ ] `search_providers("Cardiology", "Austin")` returns at least one provider.
- [ ] `check_coverage("physical therapy")` returns `{"covered": True, "copay": 40, ...}`.
- [ ] `check_coverage("dental")` returns `{"covered": False, ...}`.

## Agent Prompt
> Read `specs/06_tools_agent/skill.md` for project conventions.
> Create `src/tools_agent/__init__.py` (empty) and `src/tools_agent/tools.py` exactly as specified.
> Do not modify any other files.
