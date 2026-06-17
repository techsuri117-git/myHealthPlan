from pydantic import BaseModel, EmailStr


class LoginRequest(BaseModel):
    """Body sent by the user when logging in."""

    email: EmailStr
    password: str


class TokenResponse(BaseModel):
    """Response returned after a successful login."""

    access_token: str
    token_type: str = "bearer"


if __name__ == "__main__":
    from pydantic import ValidationError

    # Acceptance Criterion 1: valid LoginRequest constructs successfully
    req = LoginRequest(email="jane@example.com", password="secret")
    assert req.email == "jane@example.com", "email should match input"
    assert req.password == "secret", "password should match input"

    # Acceptance Criterion 2: invalid email raises ValidationError
    try:
        LoginRequest(email="not-an-email", password="x")
        raise AssertionError("Expected ValidationError was not raised for invalid email")
    except ValidationError:
        pass  # expected

    # Acceptance Criterion 3: TokenResponse defaults token_type to "bearer"
    resp = TokenResponse(access_token="abc")
    assert resp.access_token == "abc", "access_token should match input"
    assert resp.token_type == "bearer", "token_type should default to 'bearer'"

    print("All acceptance criteria passed.")
