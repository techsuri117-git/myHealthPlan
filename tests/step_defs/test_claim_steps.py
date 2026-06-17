import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from unittest.mock import patch
from fastapi.testclient import TestClient
from src.main import app
from src.auth.jwt_utils import create_access_token

scenarios("../features/submit_claim.feature")

VALID_CLAIM = {
    "claim_type": "Medical",
    "date_of_service": "2026-05-20",
    "provider_name": "Dr. Sarah Williams",
    "billed_amount": 250.00,
}


@pytest.fixture
def context():
    return {}


@pytest.fixture
def client():
    return TestClient(app)


# --- Given ---

@given(parsers.parse('I am logged in as "{email}"'))
def logged_in(context, email):
    token = create_access_token({"sub": email})
    context["headers"] = {"Authorization": f"Bearer {token}"}
    context["member_id"] = email


@given("I have 2 existing claims in storage")
def existing_claims(context):
    context["mock_claims"] = [
        {
            **VALID_CLAIM,
            "claim_id": "CLM-AAA",
            "member_id": context["member_id"],
            "status": "Pending Review",
            "submitted_at": "2026-06-01T10:00:00",
        },
        {
            **VALID_CLAIM,
            "claim_id": "CLM-BBB",
            "member_id": context["member_id"],
            "status": "Pending Review",
            "submitted_at": "2026-06-02T10:00:00",
        },
    ]


# --- When ---

@when("I POST to /claims with valid claim data")
def post_valid_claim(context, client):
    with patch("src.claims.repo.save_claim"):
        context["response"] = client.post(
            "/claims", json=VALID_CLAIM, headers=context["headers"]
        )


@when("I POST to /claims without the date_of_service field")
def post_missing_field(context, client):
    body = {k: v for k, v in VALID_CLAIM.items() if k != "date_of_service"}
    context["response"] = client.post(
        "/claims", json=body, headers=context["headers"]
    )


@when("I GET /claims")
def get_claims(context, client):
    with patch(
        "src.claims.service.get_claims_for_member",
        return_value=context.get("mock_claims", []),
    ):
        context["response"] = client.get("/claims", headers=context["headers"])


# --- Then ---

@then(parsers.parse("I receive a {status_code:d} response"))
def check_status_code(context, status_code):
    assert context["response"].status_code == status_code, (
        f"Expected {status_code}, got {context['response'].status_code}. "
        f"Body: {context['response'].text}"
    )


@then(parsers.parse('the response contains a claim_id starting with "{prefix}"'))
def check_claim_id_prefix(context, prefix):
    data = context["response"].json()
    assert "claim_id" in data, f"'claim_id' not found in response: {data}"
    assert data["claim_id"].startswith(prefix), (
        f"Expected claim_id to start with '{prefix}', got '{data['claim_id']}'"
    )


@then(parsers.parse('the claim status is "{expected_status}"'))
def check_claim_status(context, expected_status):
    data = context["response"].json()
    assert "status" in data, f"'status' not found in response: {data}"
    assert data["status"] == expected_status, (
        f"Expected status '{expected_status}', got '{data['status']}'"
    )


@then(parsers.parse("the response contains {count:d} claims"))
def check_claims_count(context, count):
    data = context["response"].json()
    assert "claims" in data, f"Expected 'claims' key in response, got: {data}"
    assert len(data["claims"]) == count, (
        f"Expected {count} claims, got {len(data['claims'])}. Response: {data}"
    )
