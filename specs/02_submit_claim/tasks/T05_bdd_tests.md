# T05 — BDD Tests

## Purpose
One test per feature scenario using pytest-bdd.
Tests run without any real file I/O — the repo is mocked.

## Depends On
T01–T04 (all implementation tasks)

## Feature Scenarios Covered
- Scenario 1: Member submits a valid claim → 201 + claim_id
- Scenario 2: Missing field rejected → 422
- Scenario 3: Member views their submitted claims → 200 + list

## Files to Create

### `tests/features/submit_claim.feature`
```gherkin
Feature: Submit a Claim via Web Form
  As a logged-in member
  I want to fill out a simple claim form
  So that I can submit a claim without calling a 1-800 number

  Scenario: Member submits a valid claim
    Given I am logged in as "jane@example.com"
    When I POST to /claims with valid claim data
    Then I receive a 201 response
    And the response contains a claim_id starting with "CLM-"
    And the claim status is "Pending Review"

  Scenario: Submission is rejected when required fields are missing
    Given I am logged in as "jane@example.com"
    When I POST to /claims without the date_of_service field
    Then I receive a 422 response

  Scenario: Member views their submitted claims
    Given I am logged in as "jane@example.com"
    And I have 2 existing claims in storage
    When I GET /claims
    Then I receive a 200 response
    And the response contains 2 claims
```

### `tests/step_defs/test_claim_steps.py`

```python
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
        {**VALID_CLAIM, "claim_id": "CLM-AAA", "member_id": context["member_id"],
         "status": "Pending Review", "submitted_at": "2026-06-01T10:00:00"},
        {**VALID_CLAIM, "claim_id": "CLM-BBB", "member_id": context["member_id"],
         "status": "Pending Review", "submitted_at": "2026-06-02T10:00:00"},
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
    with patch("src.claims.repo.get_claims_for_member",
               return_value=context.get("mock_claims", [])):
        context["response"] = client.get("/claims", headers=context["headers"])

# --- Then ---
# Agent fills in the then steps for all three scenarios
```

Rules:
- Mock `src.claims.repo.save_claim` and `src.claims.repo.get_claims_for_member` — no real file I/O.
- Each `then` step must assert the exact status code and relevant response fields.
- JWT token is created directly using `create_access_token` — no login call needed.

## Acceptance Criteria
- [ ] `pytest tests/step_defs/test_claim_steps.py -v` passes all 3 scenarios.
- [ ] Tests run with no file system access.

## Agent Prompt
> Read `specs/02_submit_claim/skill.md` for project conventions.
> Read `features/02_submit_claim_webform.feature` for scenario context.
> Create `tests/features/submit_claim.feature` and `tests/step_defs/test_claim_steps.py`.
> Fill in all `then` step definitions so all 3 scenarios pass.
> Mock all file I/O — tests must not read or write claims.json.
