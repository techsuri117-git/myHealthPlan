import json
import os
import logging
from pathlib import Path

from filelock import FileLock

logger = logging.getLogger(__name__)

CLAIMS_FILE = Path(os.getenv("CLAIMS_FILE", "data/claims.json"))


def _read_all() -> list[dict]:
    """Read all claims from the JSON file. Returns empty list if file missing."""
    if not CLAIMS_FILE.exists():
        logger.debug("Claims file %s does not exist; returning empty list.", CLAIMS_FILE)
        return []

    try:
        with CLAIMS_FILE.open("r", encoding="utf-8") as fh:
            data = json.load(fh)
            if not isinstance(data, list):
                logger.warning(
                    "Claims file %s contained non-list data; returning empty list.",
                    CLAIMS_FILE,
                )
                return []
            return data
    except json.JSONDecodeError as exc:
        logger.error("Failed to parse claims file %s: %s", CLAIMS_FILE, exc)
        return []


def _write_all(claims: list[dict]) -> None:
    """Write the full claims list back to the JSON file."""
    CLAIMS_FILE.parent.mkdir(parents=True, exist_ok=True)

    lock_path = CLAIMS_FILE.with_suffix(".json.lock")
    with FileLock(str(lock_path)):
        with CLAIMS_FILE.open("w", encoding="utf-8") as fh:
            fh.write(json.dumps(claims, indent=2))
        logger.debug("Wrote %d claim(s) to %s.", len(claims), CLAIMS_FILE)


def save_claim(claim: dict) -> None:
    """Append a new claim dict to the JSON file."""
    lock_path = CLAIMS_FILE.with_suffix(".json.lock")
    with FileLock(str(lock_path)):
        claims = _read_all()
        claims.append(claim)
        CLAIMS_FILE.parent.mkdir(parents=True, exist_ok=True)
        with CLAIMS_FILE.open("w", encoding="utf-8") as fh:
            fh.write(json.dumps(claims, indent=2))
    logger.info("Saved claim %s for member %s.", claim.get("claim_id"), claim.get("member_id"))


def get_claims_for_member(member_id: str) -> list[dict]:
    """Return only the claims belonging to the given member_id."""
    all_claims = _read_all()
    member_claims = [c for c in all_claims if c.get("member_id") == member_id]
    logger.debug(
        "Found %d claim(s) for member %s.", len(member_claims), member_id
    )
    return member_claims
