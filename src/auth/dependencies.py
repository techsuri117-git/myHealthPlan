import logging
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError
from src.auth.jwt_utils import decode_access_token

logger = logging.getLogger(__name__)

_bearer = HTTPBearer()


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(_bearer),
) -> dict:
    """
    FastAPI dependency.
    Reads the Bearer token from the Authorization header.
    Returns the token payload if valid.
    Raises HTTP 401 if token is missing or invalid.
    """
    try:
        payload: dict = decode_access_token(credentials.credentials)
        return payload
    except JWTError as exc:
        logger.warning("JWT validation failed: %s", exc)
        raise HTTPException(status_code=401, detail="Not authenticated")
