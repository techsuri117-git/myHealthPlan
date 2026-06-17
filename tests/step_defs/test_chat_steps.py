import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient
from src.main import app
from src.auth.jwt_utils import create_access_token

scenarios("../features/ai_chat.feature")


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def context():
    return {}


@pytest.fixture
def client():
    return TestClient(app)


# ---------------------------------------------------------------------------
# Given steps
# ---------------------------------------------------------------------------

@given(parsers.parse('I am logged in as "{email}"'))
def logged_in(context, client, email):
    token = create_access_token({"sub": email})
    context["headers"] = {"Authorization": f"Bearer {token}"}


@given("I have an active chat session")
def active_session(context, client):
    response = client.post("/chat/sessions", headers=context["headers"])
    assert response.status_code == 201, (
        f"Expected 201 when creating session, got {response.status_code}: {response.text}"
    )
    context["session_id"] = response.json()["session_id"]


@given("I have a session with all fields collected and status confirming")
def session_confirming(context, client):
    response = client.post("/chat/sessions", headers=context["headers"])
    assert response.status_code == 201, (
        f"Expected 201 when creating session, got {response.status_code}: {response.text}"
    )
    session_id = response.json()["session_id"]
    context["session_id"] = session_id

    # Directly update the in-memory session store so the agent sees all fields
    from src.chat.router import _sessions
    _sessions[session_id]["extracted_fields"] = {
        "claim_type": "Medical",
        "date_of_service": "2026-05-20",
        "provider_name": "Dr. Williams",
        "billed_amount": 250.0,
    }
    _sessions[session_id]["chat_status"] = "confirming"


# ---------------------------------------------------------------------------
# When steps
# ---------------------------------------------------------------------------

@when("I POST to /chat/sessions")
def post_sessions(context, client):
    context["response"] = client.post("/chat/sessions", headers=context["headers"])


@when(parsers.parse('I send the message "{message}"'))
def send_message(context, client, message):
    # extract_node always runs first; question_node/summary_node may run second.
    # Use side_effect list so each llm.invoke call gets the right mock response.
    extract_resp = MagicMock()
    followup_resp = MagicMock()

    if "Dr. Williams" in message:
        # extract_node finds some fields (claim_type still missing) → question_node
        extract_resp.content = (
            '{"claim_type": null, "date_of_service": "2026-05-20", '
            '"provider_name": "Dr. Williams", "billed_amount": 250.0}'
        )
        followup_resp.content = "What type of claim is this? (e.g., Medical, Dental, Vision)"
        side_effects = [extract_resp, followup_resp]
    elif "yes" in message.lower() or "submit" in message.lower():
        # extract_node returns nothing new; route → submit_node (no LLM call)
        extract_resp.content = "{}"
        side_effects = [extract_resp]
    else:
        # Vague message — nothing extracted → question_node
        extract_resp.content = "{}"
        followup_resp.content = "Could you tell me what type of claim this is?"
        side_effects = [extract_resp, followup_resp]

    with patch("src.chat.nodes.llm") as mock_llm:
        mock_llm.invoke.side_effect = side_effects
        with patch("src.chat.nodes.create_claim") as mock_create:
            mock_create.return_value = MagicMock(
                claim_id="CLM-TEST01", status="Pending Review"
            )
            context["response"] = client.post(
                f"/chat/sessions/{context['session_id']}/messages",
                json={"content": message},
                headers=context["headers"],
            )


# ---------------------------------------------------------------------------
# Then steps
# ---------------------------------------------------------------------------

@then(parsers.parse("I receive a {status_code:d} response"))
def check_status_code(context, status_code):
    actual = context["response"].status_code
    assert actual == status_code, (
        f"Expected HTTP {status_code}, got {actual}. Body: {context['response'].text}"
    )


@then("the response contains a session_id")
def check_session_id(context):
    body = context["response"].json()
    assert "session_id" in body, f"'session_id' not found in response: {body}"
    assert body["session_id"], "session_id must be a non-empty string"


@then("the response contains a greeting message")
def check_greeting(context):
    body = context["response"].json()
    assert "message" in body, f"'message' not found in response: {body}"
    greeting: str = body["message"]
    assert len(greeting) > 0, "Greeting message must not be empty"
    # A greeting should feel welcoming — check for common greeting words
    lower = greeting.lower()
    assert any(word in lower for word in ("hello", "hi", "welcome", "help", "assist", "claim")), (
        f"Response does not look like a greeting: {greeting}"
    )


@then("the agent asks a follow-up question")
def check_follow_up_question(context):
    body = context["response"].json()
    assert "message" in body, f"'message' not found in response: {body}"
    reply: str = body["message"]
    assert "?" in reply, (
        f"Expected a follow-up question (containing '?') but got: {reply}"
    )


@then("the response contains a claim_id")
def check_claim_id(context):
    body = context["response"].json()
    assert "message" in body, f"'message' not found in response: {body}"
    # claim_id is embedded in the agent's message text (e.g. "Claim ID: CLM-TEST01")
    assert "CLM-" in body["message"], (
        f"Expected claim ID (CLM-...) in message but got: {body['message']}"
    )


@then(parsers.parse('the chat_status is "{expected_status}"'))
def check_chat_status(context, expected_status):
    body = context["response"].json()
    assert "chat_status" in body, f"'chat_status' not found in response: {body}"
    actual = body["chat_status"]
    assert actual == expected_status, (
        f"Expected chat_status='{expected_status}', got '{actual}'"
    )


@then("the response contains a question mark")
def check_question_mark(context):
    body = context["response"].json()
    assert "message" in body, f"'message' not found in response: {body}"
    reply: str = body["message"]
    assert "?" in reply, (
        f"Expected response to contain a '?' (clarifying question) but got: {reply}"
    )
