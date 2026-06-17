import json
import logging
import re
from langchain_anthropic import ChatAnthropic
from src.chat.state import ChatState
from src.chat.prompts import (
    EXTRACT_PROMPT, QUESTION_PROMPT, SUMMARY_PROMPT, GREETING_MESSAGE
)
from src.claims.schemas import ClaimRequest
from src.claims.service import create_claim

logger = logging.getLogger(__name__)

llm = ChatAnthropic(model="claude-sonnet-4-6", temperature=0)

REQUIRED_FIELDS = ["claim_type", "date_of_service", "provider_name", "billed_amount"]


def _parse_llm_json(raw: str) -> dict:
    """Parse JSON from an LLM response robustly.
    Handles markdown code fences and responses with surrounding prose.
    """
    # Strip markdown code fences (```json ... ``` or ``` ... ```)
    cleaned = re.sub(r"```(?:json)?\s*(.*?)\s*```", r"\1", raw, flags=re.DOTALL).strip()
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        pass
    # Fall back: find the first {...} block in the text
    match = re.search(r"\{.*\}", cleaned, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass
    logger.warning("extract_node: could not parse JSON from response: %r", raw)
    return {}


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
    response = llm.invoke(messages)

    logger.info("extract_node raw response: %s", response.content)
    extracted = _parse_llm_json(response.content)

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
    missing = [f for f in REQUIRED_FIELDS if state["extracted_fields"].get(f) is None]

    messages = QUESTION_PROMPT.format_messages(
        collected_fields=json.dumps(collected),
        missing_fields=missing,
        user_message=state["messages"][-1]["content"],
    )
    response = llm.invoke(messages)

    return {
        "response": response.content,
        "chat_status": "collecting",
        "messages": state["messages"] + [{"role": "assistant", "content": response.content}],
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
        "response": response.content,
        "chat_status": "confirming",
        "messages": state["messages"] + [{"role": "assistant", "content": response.content}],
    }


# ── Node 4 ────────────────────────────────────────────────────────────────────

def submit_node(state: ChatState) -> dict:
    """
    Member confirmed — submit the claim via the claims service.
    Returns the claim ID in the response message.
    """
    fields = state["extracted_fields"]
    request = ClaimRequest(
        claim_type=fields["claim_type"],
        date_of_service=fields["date_of_service"],
        provider_name=fields["provider_name"],
        billed_amount=float(fields["billed_amount"]),
    )
    claim = create_claim(request=request, member_id=state["member_id"])
    response = (
        f"Done! Your claim has been submitted. "
        f"Claim ID: {claim.claim_id}. "
        f"Status: {claim.status}. Check your dashboard for updates."
    )

    return {
        "response": response,
        "chat_status": "completed",
        "messages": state["messages"] + [{"role": "assistant", "content": response}],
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
