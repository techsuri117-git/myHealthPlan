# Spec: Feature 03 — AI Chat Claim Agent

## What Gets Built
A LangGraph-powered conversational agent that collects claim fields
through natural language and submits the claim automatically.

## LangGraph Pipeline (runs once per user message)
```
[START]
   ↓
extract_node          ← Claude extracts fields from user message
   ↓
route_after_extract   ← conditional edge
   ↓
┌─────────────────────────────────────┐
│ question_node  (fields missing)     │
│ summary_node   (all fields done)    │
│ submit_node    (user confirmed)     │
└─────────────────────────────────────┘
   ↓
[END]
```

## Task Dependency Order

```
T01 (chat state)
  │
  └── T02 (prompts)
        │
        └── T03 (nodes)
              │
              └── T04 (graph)
                    │
                    └── T05 (router + session store)
                          │
                          └── T06 (bdd tests)
```

## Task Summary

| Task | Files Created / Modified     | Key Learning           |
|------|------------------------------|------------------------|
| T01  | src/chat/state.py            | LangGraph TypedDict    |
| T02  | src/chat/prompts.py          | ChatPromptTemplate     |
| T03  | src/chat/nodes.py            | Node functions + edges |
| T04  | src/chat/graph.py            | Graph assembly         |
| T05  | src/chat/router.py + main.py | FastAPI + sessions     |
| T06  | tests/ BDD tests             | Mocking LLM calls      |

## API Endpoints
```
POST /chat/sessions                      ← start a session, get greeting
POST /chat/sessions/{id}/messages        ← send a message, get agent reply
```

## Run the Pipeline
```bash
python run_pipeline_feature03.py
```

## Verify
```bash
pytest tests/step_defs/test_chat_steps.py -v
uvicorn src.main:app --reload
# Test at http://localhost:8000/docs
```
