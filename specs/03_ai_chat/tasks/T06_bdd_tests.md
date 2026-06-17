# T06 — BDD Tests

## Purpose
One test per feature scenario using pytest-bdd.
Claude calls are mocked — tests run fast without API costs.

## Depends On
T01–T05 (all implementation tasks)

## Feature Scenarios Covered
- Scenario 1: Create session → returns session_id + greeting
- Scenario 2: Agent extracts claim fields from natural language
- Scenario 3: Agent submits claim after confirmation
- Scenario 4: Agent asks clarifying question for vague message

## Files to Create

### `tests/features/ai_chat.feature`
```gherkin
Feature: Submit a Claim via AI Chat Agent
  As a logged-in member
  I want to describe my claim to an AI agent
  So that the agent collects the details and submits the claim for me

  Scenario: Member starts a chat session
    Given I am logged in as "jane@example.com"
    When I POST to /chat/sessions
    Then I receive a 201 response
    And the response contains a session_id
    And the response contains a greeting message

  Scenario: Agent extracts claim fields from natural language
    Given I have an active chat session
    When I send the message "I saw Dr. Williams on May 20th for a sinus infection, the bill was $250"
    Then I receive a 200 response
    And the agent asks a follow-up question

  Scenario: Agent submits claim after member confirms
    Given I have a session with all fields collected and status confirming
    When I send the message "Yes, submit it"
    Then I receive a 200 response
    And the response contains a claim_id
    And the chat_status is "completed"

  Scenario: Agent asks clarifying question for vague message
    Given I have an active chat session
    When I send the message "I had some tests done"
    Then I receive a 200 response
    And the chat_status is "collecting"
    And the response contains a question mark
```

### `tests/step_defs/test_chat_steps.py`

```python
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from src.main import app
from src.auth.jwt_utils import create_access_token

scenarios("../features/ai_chat.feature")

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

@given("I have an active chat session")
def active_session(context, client):
    response = client.post("/chat/sessions", headers=context["headers"])
    context["session_id"] = response.json()["session_id"]

@given("I have a session with all fields collected and status confirming")
def session_confirming(context, client):
    # Create session then patch the session store to have all fields + confirming status
    response = client.post("/chat/sessions", headers=context["headers"])
    session_id = response.json()["session_id"]
    context["session_id"] = session_id

    # Directly update the in-memory session store
    from src.chat.router import _sessions
    _sessions[session_id]["extracted_fields"] = {
        "claim_type": "Medical",
        "date_of_service": "2026-05-20",
        "provider_name": "Dr. Williams",
        "billed_amount": 250.0,
    }
    _sessions[session_id]["chat_status"] = "confirming"

# --- When ---

@when("I POST to /chat/sessions")
def post_sessions(context, client):
    context["response"] = client.post("/chat/sessions", headers=context["headers"])

@when(parsers.parse('I send the message "{message}"'))
def send_message(context, client, message):
    mock_llm_response = MagicMock()

    if "Dr. Williams" in message:
        # Simulate Claude extracting fields
        mock_llm_response.content = '{"claim_type": null, "date_of_service": "2026-05-20", "provider_name": "Dr. Williams", "billed_amount": 250.0}'
    elif "yes" in message.lower() or "submit" in message.lower():
        mock_llm_response.content = '{}'
    else:
        mock_llm_response.content = '{}'

    with patch("src.chat.nodes.llm") as mock_llm:
        mock_llm.invoke.return_value = mock_llm_response
        with patch("src.chat.nodes.create_claim") as mock_create:
            mock_create.return_value = MagicMock(claim_id="CLM-TEST01", status="Pending Review")
            context["response"] = client.post(
                f"/chat/sessions/{context['session_id']}/messages",
                json={"content": message},
                headers=context["headers"],
            )

# --- Then ---
# Agent fills in all then step definitions for all four scenarios
```

Rules:
- Mock `src.chat.nodes.llm` — no real Claude calls in tests.
- Mock `src.chat.nodes.create_claim` for the submit scenario.
- Each `then` step must assert status code and relevant response field.

## Acceptance Criteria
- [ ] `pytest tests/step_defs/test_chat_steps.py -v` passes all 4 scenarios.
- [ ] Tests run with no Anthropic API calls.

## Agent Prompt
> Read `specs/03_ai_chat/skill.md` for project conventions.
> Read `features/03_submit_claim_ai_chat.feature` for scenario context.
> Create `tests/features/ai_chat.feature` and `tests/step_defs/test_chat_steps.py`.
> Fill in all `then` step definitions so all 4 scenarios pass.
> Mock all LLM calls — tests must not call the Anthropic API.
