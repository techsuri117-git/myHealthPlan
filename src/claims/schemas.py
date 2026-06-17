from pydantic import BaseModel


class ClaimRequest(BaseModel):
    """Body sent by the member when submitting a claim."""

    claim_type: str
    date_of_service: str  # YYYY-MM-DD format
    provider_name: str
    billed_amount: float


class ClaimResponse(BaseModel):
    """A single claim returned by the API."""

    claim_id: str
    member_id: str
    claim_type: str
    date_of_service: str
    provider_name: str
    billed_amount: float
    status: str
    submitted_at: str


class ClaimsListResponse(BaseModel):
    """Response for GET /claims — list of claims."""

    claims: list[ClaimResponse]
    total: int


if __name__ == "__main__":
    from pydantic import ValidationError

    # Acceptance Criterion 1: Valid ClaimRequest constructs without error.
    claim = ClaimRequest(
        claim_type="Medical",
        date_of_service="2026-05-20",
        provider_name="Dr. Smith",
        billed_amount=250.00,
    )
    assert claim.claim_type == "Medical"
    assert claim.date_of_service == "2026-05-20"
    assert claim.provider_name == "Dr. Smith"
    assert claim.billed_amount == 250.00
    print("✓ Criterion 1 passed: Valid ClaimRequest constructs without error.")

    # Acceptance Criterion 2: ClaimRequest with missing fields raises ValidationError.
    try:
        ClaimRequest(claim_type="Medical", billed_amount=250.00)  # type: ignore[call-arg]
        raise AssertionError("Expected ValidationError was not raised.")
    except ValidationError as exc:
        missing_fields = {err["loc"][0] for err in exc.errors()}
        assert "date_of_service" in missing_fields, "Expected 'date_of_service' to be missing."
        assert "provider_name" in missing_fields, "Expected 'provider_name' to be missing."
        print("✓ Criterion 2 passed: Missing fields correctly raise ValidationError.")

    # Acceptance Criterion 3: Empty ClaimsListResponse constructs without error.
    response = ClaimsListResponse(claims=[], total=0)
    assert response.claims == []
    assert response.total == 0
    print("✓ Criterion 3 passed: ClaimsListResponse(claims=[], total=0) constructs without error.")

    print("\nAll acceptance criteria passed.")
