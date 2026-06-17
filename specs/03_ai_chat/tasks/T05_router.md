# T05 — FastAPI Chat Router + Session Store

## Purpose
Two FastAPI endpoints and a simple in-memory session store.
This is how the React frontend (or any client) talks to the LangGraph agent.

## Depends On
T01–T04 (all chat internals)

## Feature Scenarios Enabled
- Scenario 1: POST /chat/sessions → creates session, returns greeting
- Scenario 2–4: POST /chat/sessions/{id}/messages → sends message, returns agent response

## File to Create

### `src/chat/router.py`

```python
import logging
import uuid
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from src.auth.dependencies import get_current_user
from src.chat.graph import chat_graph
from src.chat.prompts import GREETING_MESSAGE

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/chat", tags=["chat"])

# ── In-memory session store ───────────────────────────────────────────────────
# dict of session_id → ChatState dict
# Sessions are lost when the server restarts — fine for learning.
_sessions: dict[str, dict] = {}

# ── Pydantic schemas ──────────────────────────────────────────────────────────

class SessionResponse(BaseModel):
    session_id: str
    message: str       # the greeting

class MessageRequest(BaseModel):
    content: str       # what the member typed

class MessageResponse(BaseModel):
    session_id: str
    message: str       # the agent's reply
    chat_status: str   # collecting | confirming | completed


# ── Endpoints ─────────────────────────────────────────────────────────────────

@router.post("/sessions", response_model=SessionResponse, status_code=201)
def create_session(current_user: dict = Depends(get_current_user)):
    """
    POST /chat/sessions
    Creates a new chat session for the logged-in member.
    Returns a session_id and the greeting message.
    """
    session_id = "sess-" + uuid.uuid4().hex[:8]
    member_id  = current_user["sub"]
    name       = member_id.split("@")[0].capitalize()

    greeting = GREETING_MESSAGE.format(name=name)

    _sessions[session_id] = {
        "session_id": session_id,
        "member_id":  member_id,
        "messages":   [{"role": "assistant", "content": greeting}],
        "extracted_fields": {
            "claim_type":      None,
            "date_of_service": None,
            "provider_name":   None,
            "billed_amount":   None,
        },
        "chat_status": "collecting",
        "response":    greeting,
    }

    logger.info("Created session %s for %s", session_id, member_id)
    return SessionResponse(session_id=session_id, message=greeting)


@router.post("/sessions/{session_id}/messages", response_model=MessageResponse)
def send_message(
    session_id: str,
    body: MessageRequest,
    current_user: dict = Depends(get_current_user),
):
    """
    POST /chat/sessions/{session_id}/messages
    Sends a member message to the agent and returns the agent's response.
    Runs one pass through the LangGraph pipeline.
    """
    if session_id not in _sessions:
        raise HTTPException(status_code=404, detail="Session not found")

    session = _sessions[session_id]

    if session["chat_status"] == "completed":
        return MessageResponse(
            session_id=session_id,
            message="This claim has already been submitted. Start a new session to submit another.",
            chat_status="completed",
        )

    # Append user message to history
    session["messages"].append({"role": "user", "content": body.content})

    # Run one pass through the LangGraph pipeline
    updated = chat_graph.invoke(session)

    # Persist updated state back to session store
    _sessions[session_id] = updated

    logger.info("Session %s status: %s", session_id, updated["chat_status"])
    return MessageResponse(
        session_id=session_id,
        message=updated["response"],
        chat_status=updated["chat_status"],
    )
```

### Update `src/main.py`
Register the chat router:
```python
from src.chat.router import router as chat_router
app.include_router(chat_router)
```

## Acceptance Criteria
- [ ] `POST /chat/sessions` returns 201 with `session_id` and a greeting message.
- [ ] `POST /chat/sessions/{id}/messages` returns the agent's response.
- [ ] Both endpoints return 401 without a JWT token.
- [ ] `POST /chat/sessions/{id}/messages` with unknown session_id returns 404.

## Agent Prompt
> Read `specs/03_ai_chat/skill.md` for project conventions.
> Create `src/chat/router.py` exactly as specified.
> Update `src/main.py` to register the chat router.
> Output the complete updated `src/main.py`.
> Do not modify any other files.
