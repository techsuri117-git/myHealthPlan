import logging
from src.auth.password_utils import hash_password

logger = logging.getLogger(__name__)

# Hardcoded users for learning purposes.
# Key = email, Value = dict with user details.
USERS: dict[str, dict] = {
    "jane@example.com": {
        "email": "jane@example.com",
        "password_hash": hash_password("secret"),
        "full_name": "Jane Doe",
        "member_id": "member-001",
    }
}


def get_user(email: str) -> dict | None:
    """Return the user dict for the given email, or None if not found."""
    return USERS.get(email)
