# T03 — LangGraph Nodes

## Purpose
Each node is a Python function that reads state, does one job, and returns
only the state keys it changed. This is the core of LangGraph.

## Depends On
T01 (state), T02 (prompts)

## Feature Scenarios Enabled
All (every scenario goes through at least 2 nodes)

## File to Create

### `src/chat/nodes.py`

```python
import json
import logging
from langchain_anthropic import ChatAnthropic
from src.chat.state import ChatState
from src.chat.prompts import (
    EXTRACT_PROMPT, QUESTION_PROMPT, SUMMARY_PROMPT, GREETING_MESSAGE
)

logger = logging.getLogger(__name__)

llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0)

REQUIRED_FIELDS = ["claim_type", "date_of_service", "provider_name", "billed_amount"]


# ── Node 1 ────────────────────────────────────────────────────────────────────

def extract_node(state: ChatState) -> dict:
    """
    Send the latest user message to Claude.
    Claude returns a JSON object with any claim fields it found.
    Merge newly extracted fields into existing extracted_fields.
    Fields already collected are never overwritten with None.
    """
    user_message = state["messages"][-1]["content"]
    
    messages = EXTRACT_PROMPT.format_messages(user_message=user_message)
    response  = llm.invoke(messages)
    
    try:
        extracted = json.loads(response.content)
    except json.JSONDecodeError:
        logger.warning("Claude returned non-JSON in extract_node: %s", response.content)
        extracted = {}
    
    # Merge: only update a field if Claude found a value (not null)
    current = state["extracted_fields"].copy()
    for field, value in extracted.items():
        if value is not None:
            current[field] = value
    
    logger.info("Extracted fields so far: %s", current)
    return {"extracted_fields": current}


# ── Node 2 ────────────────────────────────────────────────────────────────────

def question_node(state: ChatState) -> dict:
    """
    Ask Claude what the next question should be to collect a missing field.
    Returns the question as the response text.
    """
    collected = {k: v for k, v in state["extracted_fields"].items() if v is not None}
    missing   = [f for f in REQUIRED_FIELDS if state["extracted_fields"].get(f) is None]
    
    messages = QUESTION_PROMPT.format_messages(
        collected_fields=json.dumps(collected),
        missing_fields=missing,
        user_message=state["messages"][-1]["content"],
    )
    response = llm.invoke(messages)
    
    return {
        "response":    response.content,
        "chat_status": "collecting",
        "messages":    state["messages"] + [{"role": "assistant", "content": response.content}],
    }


# ── Node 3 ────────────────────────────────────────────────────────────────────

def summary_node(state: ChatState) -> dict:
    """
    All fields are collected — present a summary and ask for confirmation.
    """
    fields = state["extracted_fields"]
    claim_details = (
        f"- Type: {fields['claim_type']}\n"
        f"- Date of Service: {fields['date_of_service']}\n"
        f"- Provider: {fields['provider_name']}\n"
        f"- Amount Billed: ${fields['billed_amount']}"
    )
    messages = SUMMARY_PROMPT.format_messages(claim_details=claim_details)
    response = llm.invoke(messages)
    
    return {
        "response":    response.content,
        "chat_status": "confirming",
        "messages":    state["messages"] + [{"role": "assistant", "content": response.content}],
    }


# ── Node 4 ────────────────────────────────────────────────────────────────────

def submit_node(state: ChatState) -> dict:
    """
    Member confirmed — submit the claim via the claims service.
    Returns the claim ID in the response message.
    """
    from src.claims.schemas import ClaimRequest
    from src.claims.service import create_claim
    
    fields = state["extracted_fields"]
    request = ClaimRequest(
        claim_type      = fields["claim_type"],
        date_of_service = fields["date_of_service"],
        provider_name   = fields["provider_name"],
        billed_amount   = float(fields["billed_amount"]),
    )
    claim    = create_claim(request=request, member_id=state["member_id"])
    response = (
        f"Done! Your claim has been submitted. "
        f"Claim ID: {claim.claim_id}. "
        f"Status: {claim.status}. Check your dashboard for updates."
    )
    
    return {
        "response":    response,
        "chat_status": "completed",
        "messages":    state["messages"] + [{"role": "assistant", "content": response}],
    }


# ── Conditional edge ──────────────────────────────────────────────────────────

def route_after_extract(state: ChatState) -> str:
    """
    Decides which node runs after extract_node.
    - "confirming" status + user says yes → submit_node
    - All fields collected → summary_node
    - Fields still missing → question_node
    """
    if state["chat_status"] == "confirming":
        last_message = state["messages"][-1]["content"].lower()
        if any(word in last_message for word in ["yes", "confirm", "submit", "correct"]):
            return "submit_node"
        else:
            return "summary_node"
    
    missing = [f for f in REQUIRED_FIELDS if state["extracted_fields"].get(f) is None]
    if missing:
        return "question_node"
    return "summary_node"
```

## Acceptance Criteria
- [ ] `from src.chat.nodes import extract_node, question_node, summary_node, submit_node, route_after_extract` imports without error.
- [ ] `extract_node` never raises an exception if Claude returns invalid JSON.
- [ ] `route_after_extract` returns `"question_node"` when fields are missing.
- [ ] `route_after_extract` returns `"summary_node"` when all fields collected.
- [ ] `route_after_extract` returns `"submit_node"` when status is confirming and user says yes.

## Agent Prompt
> Read `specs/03_ai_chat/skill.md` for project conventions.
> Create `src/chat/nodes.py` with all four node functions and the conditional edge function.
> Follow the implementation exactly as specified.
> Do not modify any other files.
