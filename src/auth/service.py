import logging
from src.auth.users import get_user
from src.auth.password_utils import verify_password
from src.auth.jwt_utils import create_access_token

logger = logging.getLogger(__name__)


def login(email: str, password: str) -> str:
    """
    Check credentials and return a JWT token.
    Raises ValueError("Invalid credentials") if login fails.
    Same error message whether user not found OR wrong password.
    """
    user = get_user(email)
    if user is None:
        logger.warning("Login attempt for unknown email: %s", email)
        raise ValueError("Invalid credentials")

    if not verify_password(password, user["password_hash"]):
        logger.warning("Invalid password for email: %s", email)
        raise ValueError("Invalid credentials")

    token = create_access_token({"sub": email})
    logger.info("Successful login for email: %s", email)
    return token
