# T01 — Chat State (LangGraph TypedDict)

## Purpose
Define the data that flows through the LangGraph pipeline.
Every node reads from and writes to this state.
This is the foundation — all other tasks depend on it.

## Depends On
None — always first.

## Feature Scenarios Enabled
All (state is shared across all nodes)

## Files to Create

### `src/chat/__init__.py`
Empty file.

### `src/chat/state.py`

```python
from typing import TypedDict

class ChatState(TypedDict):
    # Who is chatting
    session_id: str
    member_id: str

    # Full conversation history — list of {"role": "user"|"assistant", "content": "..."}
    messages: list[dict]

    # Fields Claude is trying to collect from the member
    extracted_fields: dict   # keys: claim_type, date_of_service, provider_name, billed_amount

    # Controls which node runs next
    # "collecting"  → still gathering fields
    # "confirming"  → all fields collected, waiting for member to confirm
    # "completed"   → claim submitted
    chat_status: str

    # The text response to send back to the member after this graph run
    response: str
```

## Key Concept — Why TypedDict?
LangGraph requires state to be a TypedDict so it can:
1. Merge partial updates from each node (each node returns only changed keys)
2. Validate state shape at runtime
3. Display state clearly in LangSmith traces

## Acceptance Criteria
- [ ] `from src.chat.state import ChatState` imports without error.
- [ ] `ChatState` has all 6 fields listed above.

## Agent Prompt
> Read `specs/03_ai_chat/skill.md` for project conventions.
> Create `src/chat/__init__.py` (empty) and `src/chat/state.py` with the ChatState TypedDict.
> Do not add any logic — just the type definition.
> Do not modify any other files.
