# Skill: AI Chat Claim Agent — Agent Context

## What You Are Building
A conversational AI agent that collects claim details from the member
through natural language chat and submits the claim on their behalf.

## Goal
Learn LangGraph multi-node pipelines, LangChain LLM calls, Claude tool_use,
and stateful conversation — all in one feature.

## Source of Truth
- Feature spec: `features/03_submit_claim_ai_chat.feature`
- Do NOT add endpoints or behaviors not covered by the spec.

## Tech Stack
| Concern            | Tool                              |
|-------------------|-----------------------------------|
| LLM               | Claude (via langchain_anthropic)  |
| Pipeline          | LangGraph                         |
| Prompt templates  | LangChain ChatPromptTemplate      |
| Session storage   | In-memory Python dict             |
| API framework     | FastAPI (already set up)          |
| Auth              | JWT via existing get_current_user |
| Observability     | LangSmith (automatic via env vars)|

## Project Layout — New Files to Create
```
src/
  chat/
    __init__.py
    state.py       ← LangGraph TypedDict for conversation state
    prompts.py     ← prompt templates for each node
    nodes.py       ← LangGraph node functions
    graph.py       ← assembles the LangGraph pipeline
    router.py      ← FastAPI endpoints + in-memory session store
```

## Existing File to Update
- `src/main.py` — register the chat router

## LangGraph Pipeline (one run per user message)
```
[START]
   ↓
extract_node    ← Claude extracts claim fields from user message
   ↓
router_node     ← conditional: what comes next?
   ↓
┌──────────────────────────────────────┐
│ question_node  ← fields still missing│
│ summary_node   ← all fields collected│
│ submit_node    ← user confirmed      │
└──────────────────────────────────────┘
   ↓
[END] → return response text to FastAPI
```

## Conversation State (what lives in session between messages)
```python
{
  "session_id":       "sess-abc123",
  "member_id":        "jane@example.com",
  "messages":         [{"role": "user"|"assistant", "content": "..."}],
  "extracted_fields": {
      "claim_type":      None,   # Medical / Dental / Vision / Pharmacy
      "date_of_service": None,   # YYYY-MM-DD
      "provider_name":   None,
      "billed_amount":   None    # float
  },
  "chat_status":      "collecting" | "confirming" | "completed"
}
```

## Coding Conventions
- All existing Feature 01/02 conventions apply.
- Use `langchain_anthropic.ChatAnthropic` — model `claude-sonnet-4-6`.
- Use `ChatPromptTemplate.from_messages()` for all prompts.
- Claude must return JSON when extracting fields — use a system prompt that enforces this.
- LangGraph nodes are plain Python functions — no async.
- Session store is a module-level dict in `router.py` — simple for learning.

## Environment Variables
```
ANTHROPIC_API_KEY=<already set>
LANGCHAIN_TRACING_V2=true       (already set — LangSmith traces automatically)
```

## What the Agent Must NOT Do
- Do not use DynamoDB for sessions — use in-memory dict.
- Do not use streaming responses — simple request/response only.
- Do not add user registration, file upload, or any endpoint not in the spec.
- Do not use async def in LangGraph nodes.
