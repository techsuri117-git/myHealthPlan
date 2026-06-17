# T04 — LangGraph Graph Assembly

## Purpose
Wire all nodes together into a compiled LangGraph pipeline.
This is where conditional edges are defined — the logic that decides
which node runs after extract_node.

## Depends On
T01 (state), T03 (nodes)

## Feature Scenarios Enabled
All (graph is the orchestration layer)

## File to Create

### `src/chat/graph.py`

```python
"""
Chat agent LangGraph pipeline.

Graph shape:

  [START]
     │
  extract_node         ← Claude extracts fields from user message
     │
  route_after_extract  ← conditional edge
     │
  ┌──────────────────────────────────────┐
  │ question_node  (fields still missing)│
  │ summary_node   (all fields collected)│
  │ submit_node    (user confirmed)      │
  └──────────────────────────────────────┘
     │
  [END]

Each run of the graph = one user message.
State (extracted_fields, messages, chat_status) is stored in session
between runs — the graph does not persist state itself.
"""
from langgraph.graph import StateGraph, END
from src.chat.state import ChatState
from src.chat.nodes import (
    extract_node,
    question_node,
    summary_node,
    submit_node,
    route_after_extract,
)


def build_chat_graph():
    """Compile and return the chat agent pipeline."""
    graph = StateGraph(ChatState)

    graph.add_node("extract_node",  extract_node)
    graph.add_node("question_node", question_node)
    graph.add_node("summary_node",  summary_node)
    graph.add_node("submit_node",   submit_node)

    graph.set_entry_point("extract_node")

    graph.add_conditional_edges(
        "extract_node",
        route_after_extract,
        {
            "question_node": "question_node",
            "summary_node":  "summary_node",
            "submit_node":   "submit_node",
        },
    )

    graph.add_edge("question_node", END)
    graph.add_edge("summary_node",  END)
    graph.add_edge("submit_node",   END)

    return graph.compile()


# Module-level compiled graph — built once, reused for all sessions
chat_graph = build_chat_graph()
```

## Key Concept — Why Conditional Edges?
`add_conditional_edges` lets LangGraph call a function to decide which
node runs next — this is how the agent "thinks" about what to do.
Without this, the graph would always follow the same fixed path.

## Acceptance Criteria
- [ ] `from src.chat.graph import chat_graph` imports without error.
- [ ] `chat_graph` is a compiled LangGraph object.

## Agent Prompt
> Read `specs/03_ai_chat/skill.md` for project conventions.
> Create `src/chat/graph.py` exactly as specified above.
> Do not modify any other files.
