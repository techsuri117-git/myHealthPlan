# T09 — BDD Tests (pytest-bdd)

## Purpose
One test per feature scenario using pytest-bdd.
The feature file IS the test documentation — no DynamoDB mocking needed
because T02 uses an in-memory store.

## Depends On
T01–T08 (all implementation tasks complete)

## Feature Scenarios Covered
- Scenario 1: Successful login
- Scenario 2: Wrong password is rejected
- Scenario 3: Protected routes require a token

## Files to Create

### `tests/features/member_login.feature`
Exact copy of `features/01_member_login.feature` — no changes.

### `tests/conftest.py`
```python
import pytest
from fastapi.testclient import TestClient
from src.main import app

@pytest.fixture
def client():
    return TestClient(app)
```

### `tests/step_defs/test_login_steps.py`

```python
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
# Agent fills in the then steps based on the feature file scenarios
```

Rules:
- Step strings must match the feature file word-for-word.
- No mocking needed — the in-memory user store works directly.
- Each `then` step must assert both the status code and response body.

## Acceptance Criteria
- [ ] `pytest tests/ -v` passes with all 3 scenarios green.
- [ ] Tests run with no network or database access.

## Agent Prompt
> Read `specs/01_member_login/skill.md` for project conventions.
> Read `features/01_member_login.feature` for exact scenario text.
> Read `specs/01_member_login/tasks/T09_bdd_tests.md` for requirements.
> Create `tests/features/member_login.feature`, `tests/conftest.py`,
> and `tests/step_defs/test_login_steps.py`.
> Fill in all `then` step definitions so all 3 scenarios pass.
> Step strings must match the feature file exactly.
