import os
import logging
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError

logger = logging.getLogger(__name__)

SECRET_KEY  = os.getenv("JWT_SECRET", "my-simple-secret")
ALGORITHM   = os.getenv("JWT_ALGORITHM", "HS256")
EXPIRE_MINS = int(os.getenv("JWT_EXPIRE_MINUTES", "60"))


def create_access_token(data: dict) -> str:
    """
    Encode data into a signed JWT.
    Automatically adds an exp (expiry) claim.
    """
    payload = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=EXPIRE_MINS)
    payload["exp"] = expire
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    logger.debug("Access token created for subject: %s", payload.get("sub"))
    return token


def decode_access_token(token: str) -> dict:
    """
    Verify and decode a JWT.
    Returns the payload dict on success.
    Raises JWTError if the token is invalid or expired.
    """
    payload: dict = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    logger.debug("Access token decoded for subject: %s", payload.get("sub"))
    return payload


if __name__ == "__main__":
    # Acceptance Criteria Verification

    # Criterion 1: A token created with {"sub": "jane@example.com"} decodes back correctly.
    test_data = {"sub": "jane@example.com"}
    token = create_access_token(test_data)
    decoded = decode_access_token(token)
    assert decoded["sub"] == "jane@example.com", (
        f"Expected sub='jane@example.com', got '{decoded['sub']}'"
    )
    assert "exp" in decoded, "Expected 'exp' claim in decoded payload"
    print("Criterion 1 PASSED: Token encodes and decodes correctly.")

    # Criterion 2: Decoding a tampered token raises JWTError.
    tampered_token = token + "tampered"
    try:
        decode_access_token(tampered_token)
        raise AssertionError("Expected JWTError was not raised for tampered token.")
    except JWTError:
        print("Criterion 2 PASSED: Tampered token correctly raises JWTError.")

    print("All acceptance criteria passed.")
