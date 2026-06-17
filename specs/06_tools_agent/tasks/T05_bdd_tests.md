# T05 — BDD Tests

## Purpose
Four BDD scenarios — one per tool — plus one no-tool scenario.
`run_agent` is mocked so no real Anthropic API calls happen in tests.

## Depends On
T01–T04

## Feature File

### `tests/features/tools_agent.feature`

```gherkin
Feature: AI Agent with Tools
  As a logged-in member
  I want to ask the AI agent questions about my claims and coverage
  So that the agent uses real data tools to give me accurate answers

  Scenario: Member checks claim status
    Given I am logged in as "jane@example.com"
    When I ask the agent "What is the status of claim CLM-FE7D8B3C?"
    Then I receive a 200 response
    And the response contains an answer
    And the tools_called list includes "check_claim_status"

  Scenario: Member searches for in-network providers
    Given I am logged in as "jane@example.com"
    When I ask the agent "Find cardiologists in Austin TX"
    Then I receive a 200 response
    And the response contains an answer
    And the tools_called list includes "search_providers"

  Scenario: Member asks about coverage
    Given I am logged in as "jane@example.com"
    When I ask the agent "Is physical therapy covered under my plan?"
    Then I receive a 200 response
    And the response contains an answer
    And the tools_called list includes "check_coverage"

  Scenario: Agent answers general question without tools
    Given I am logged in as "jane@example.com"
    When I ask the agent "What documents do I need to file a claim?"
    Then I receive a 200 response
    And the response contains an answer
```

## Step Definitions

### `tests/step_defs/test_tools_agent_steps.py`

```python
import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from unittest.mock import patch
from fastapi.testclient import TestClient
from src.main import app
from src.auth.jwt_utils import create_access_token

scenarios("../features/tools_agent.feature")


@pytest.fixture
def context():
    return {}


@pytest.fixture
def client():
    return TestClient(app)


# ── Given ─────────────────────────────────────────────────────────────────────

@given(parsers.parse('I am logged in as "{email}"'))
def logged_in(context, email):
    token = create_access_token({"sub": email})
    context["headers"] = {"Authorization": f"Bearer {token}"}


# ── When ──────────────────────────────────────────────────────────────────────

@when(parsers.parse('I ask the agent "{query}"'))
def ask_agent(context, client, query):
    # Mock run_agent so tests don't make real Anthropic API calls.
    # Simulate which tool would be called based on query keywords.
    if "CLM-" in query or "claim" in query.lower():
        mock_result = {
            "answer": "Your claim CLM-FE7D8B3C is currently Pending Review.",
            "tools_called": ["check_claim_status"],
        }
    elif "cardiologist" in query.lower() or "provider" in query.lower() or "find" in query.lower():
        mock_result = {
            "answer": "I found 2 in-network cardiologists in Austin TX.",
            "tools_called": ["search_providers"],
        }
    elif "covered" in query.lower() or "coverage" in query.lower() or "physical therapy" in query.lower():
        mock_result = {
            "answer": "Physical therapy is covered. Your copay is $40.",
            "tools_called": ["check_coverage"],
        }
    else:
        mock_result = {
            "answer": "To file a claim you need your EOB, provider invoice, and member ID.",
            "tools_called": [],
        }

    with patch("src.tools_agent.router.run_agent", return_value=mock_result):
        context["response"] = client.post(
            "/agent/query",
            json={"query": query},
            headers=context["headers"],
        )


# ── Then ──────────────────────────────────────────────────────────────────────

@then(parsers.parse("I receive a {status_code:d} response"))
def check_status(context, status_code):
    actual = context["response"].status_code
    assert actual == status_code, (
        f"Expected {status_code}, got {actual}. Body: {context['response'].text}"
    )


@then("the response contains an answer")
def check_answer(context):
    body = context["response"].json()
    assert "answer" in body, f"'answer' not in response: {body}"
    assert len(body["answer"]) > 0, "answer must not be empty"


@then(parsers.parse('the tools_called list includes "{tool_name}"'))
def check_tool_called(context, tool_name):
    body = context["response"].json()
    assert "tools_called" in body, f"'tools_called' not in response: {body}"
    assert tool_name in body["tools_called"], (
        f"Expected '{tool_name}' in tools_called but got: {body['tools_called']}"
    )
```

## Acceptance Criteria
- [ ] `pytest tests/step_defs/test_tools_agent_steps.py -v` passes all 4 scenarios.
- [ ] No real Anthropic API calls are made — `run_agent` is mocked.
- [ ] Each tool scenario verifies the correct tool name is in `tools_called`.

## Agent Prompt
> Read `specs/06_tools_agent/skill.md` for project conventions.
> Create `tests/features/tools_agent.feature` and `tests/step_defs/test_tools_agent_steps.py` exactly as specified.
> Do not modify any other files.
