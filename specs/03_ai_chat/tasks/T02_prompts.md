# T02 — Prompt Templates

## Purpose
All Claude prompts in one place — one template per LangGraph node.
Keeping prompts separate from node logic makes them easy to tune.

## Depends On
T01 (chat state — needed to understand what fields exist)

## Feature Scenarios Enabled
All (every node uses a prompt)

## File to Create

### `src/chat/prompts.py`

```python
from langchain_core.prompts import ChatPromptTemplate

# ── Extract node ─────────────────────────────────────────────────────────────
# Claude reads the user message and extracts any claim fields it can find.
# Returns ONLY a JSON object — no prose.

EXTRACT_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a health insurance claim assistant.
Extract claim information from the member's message.
Return ONLY a valid JSON object with these exact keys:
{{
  "claim_type": "Medical|Dental|Vision|Pharmacy or null",
  "date_of_service": "YYYY-MM-DD or null",
  "provider_name": "string or null",
  "billed_amount": number or null
}}
Only include values you are confident about. Use null for anything not mentioned.
Do not include any text outside the JSON object."""),
    ("human", "{user_message}"),
])

# ── Question node ─────────────────────────────────────────────────────────────
# Claude decides what to ask next based on which fields are still missing.

QUESTION_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a friendly health insurance claim assistant.
Your job is to collect these 4 fields from the member:
- claim_type (Medical, Dental, Vision, or Pharmacy)
- date_of_service (the date they saw the provider)
- provider_name (doctor or facility name)
- billed_amount (the total amount billed)

Already collected: {collected_fields}
Still missing: {missing_fields}

Ask ONE short, friendly question to get the next missing field.
Do not ask for fields already collected. Keep it conversational."""),
    ("human", "{user_message}"),
])

# ── Summary node ──────────────────────────────────────────────────────────────
# Claude presents all collected fields for the member to confirm.

SUMMARY_PROMPT = ChatPromptTemplate.from_messages([
    ("system", """You are a health insurance claim assistant.
Present the following claim details clearly and ask the member to confirm.
End with: "Shall I submit this claim? Reply Yes to confirm or No to make changes."

Claim details:
{claim_details}"""),
    ("human", "Please summarize what you have collected."),
])

# ── Greeting ──────────────────────────────────────────────────────────────────
# Static greeting — no LLM call needed.

GREETING_MESSAGE = (
    "Hi {name}! I'm your claim assistant. "
    "Tell me what happened and I'll help you submit a claim. "
    "You can describe your visit in plain English."
)
```

Rules:
- Use double braces `{{` and `}}` inside f-string-style system prompts to escape
  LangChain's template variables.
- `GREETING_MESSAGE` is a plain string — not a ChatPromptTemplate.
- Do not add prompts not listed above.

## Acceptance Criteria
- [ ] `from src.chat.prompts import EXTRACT_PROMPT, QUESTION_PROMPT, SUMMARY_PROMPT, GREETING_MESSAGE` imports without error.
- [ ] `EXTRACT_PROMPT.format_messages(user_message="I saw Dr. Smith")` returns a list of messages.

## Agent Prompt
> Read `specs/03_ai_chat/skill.md` for project conventions.
> Create `src/chat/prompts.py` with all four prompt definitions exactly as specified.
> Do not modify any other files.
