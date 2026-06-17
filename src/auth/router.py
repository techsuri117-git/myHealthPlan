import logging
from fastapi import APIRouter, HTTPException
from src.auth.schemas import LoginRequest, TokenResponse
from src.auth.service import login

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login_endpoint(body: LoginRequest) -> TokenResponse:
    """POST /auth/login — returns a JWT token on success."""
    try:
        token = login(email=body.email, password=body.password)
    except ValueError as exc:
        logger.warning("Login failed: %s", exc)
        raise HTTPException(status_code=401, detail=str(exc))

    return TokenResponse(access_token=token, token_type="bearer")
