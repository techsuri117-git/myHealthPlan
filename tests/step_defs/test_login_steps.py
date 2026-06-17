import pytest
from pytest_bdd import scenarios, given, when, then, parsers
from fastapi.testclient import TestClient
from src.main import app

scenarios("../features/member_login.feature")


@pytest.fixture
def context():
    return {}


@pytest.fixture
def client():
    return TestClient(app)


# --- Given ---

@given(parsers.parse('I am a registered member with email "{email}" and password "{password}"'))
def registered_member(context, email, password):
    context["email"] = email
    context["password"] = password


@given(parsers.parse('I am a registered member with email "{email}"'))
def registered_member_no_password(context, email):
    context["email"] = email


# --- When ---

@when("I POST to /auth/login with my credentials")
def post_login(context, client):
    context["response"] = client.post(
        "/auth/login",
        json={"email": context["email"], "password": context["password"]},
    )


@when("I POST to /auth/login with the wrong password")
def post_wrong_password(context, client):
    context["response"] = client.post(
        "/auth/login",
        json={"email": context["email"], "password": "wrongpassword"},
    )


@when("I call GET /claims without an access token")
def get_claims_no_token(context, client):
    context["response"] = client.get("/claims")


# --- Then ---

@then("I should receive a 200 status code")
def assert_200(context):
    assert context["response"].status_code == 200, (
        f"Expected 200, got {context['response'].status_code}. "
        f"Body: {context['response'].text}"
    )


@then("the response should contain an access_token")
def assert_access_token(context):
    body = context["response"].json()
    assert "access_token" in body, f"'access_token' not found in response: {body}"
    assert isinstance(body["access_token"], str), "access_token must be a string"
    assert len(body["access_token"]) > 0, "access_token must not be empty"


@then(parsers.parse('the token_type should be "{token_type}"'))
def assert_token_type(context, token_type):
    body = context["response"].json()
    assert "token_type" in body, f"'token_type' not found in response: {body}"
    assert body["token_type"] == token_type, (
        f"Expected token_type '{token_type}', got '{body['token_type']}'"
    )


@then("I should receive a 401 status code")
def assert_401(context):
    assert context["response"].status_code == 401, (
        f"Expected 401, got {context['response'].status_code}. "
        f"Body: {context['response'].text}"
    )


@then(parsers.parse('the response should contain the message "{message}"'))
def assert_message(context, message):
    body = context["response"].json()
    # FastAPI HTTPException returns {"detail": "..."} by default
    detail = body.get("detail", "")
    assert message in detail, (
        f"Expected message '{message}' in detail, got: '{detail}'. Full body: {body}"
    )
