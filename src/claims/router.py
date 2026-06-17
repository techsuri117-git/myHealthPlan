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
    logger.info("Submitting new claim for member: %s", member_id)
    claim = create_claim(member_id=member_id, request=body)
    logger.info("Claim created successfully: %s for member: %s", claim.claim_id, member_id)
    return claim


@router.get("", response_model=ClaimsListResponse)
def get_claims(
    current_user: dict = Depends(get_current_user),
):
    """
    GET /claims
    Return all claims for the logged-in member.
    """
    member_id = current_user["sub"]
    logger.info("Fetching claims for member: %s", member_id)
    claims = list_claims(member_id=member_id)
    logger.info("Found %d claim(s) for member: %s", len(claims), member_id)
    return ClaimsListResponse(claims=claims, total=len(claims))
