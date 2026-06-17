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
    claim_id = "CLM-" + uuid4().hex[:8].upper()
    status = "Pending Review"
    submitted_at = datetime.now(timezone.utc).isoformat()

    claim = ClaimResponse(
        claim_id=claim_id,
        member_id=member_id,
        claim_type=request.claim_type,
        date_of_service=request.date_of_service,
        provider_name=request.provider_name,
        billed_amount=request.billed_amount,
        status=status,
        submitted_at=submitted_at,
    )

    logger.info("Creating claim %s for member %s", claim_id, member_id)
    save_claim(claim.model_dump())
    logger.info("Claim %s saved successfully", claim_id)

    return claim


def list_claims(member_id: str) -> list[ClaimResponse]:
    """
    Return all claims for the given member as ClaimResponse objects.
    """
    logger.info("Listing claims for member %s", member_id)
    raw_claims = get_claims_for_member(member_id)
    return [ClaimResponse(**claim) for claim in raw_claims]
