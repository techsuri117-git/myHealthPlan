# T03 — Claude Agent with Tool Use

## Purpose
Implement the tool_use loop using the Anthropic SDK directly.
This shows exactly how Claude's function calling works at the API level —
no LangChain abstractions. Every tool call is visible and understandable.

## Key Concept: Tool Use Loop
```
1. Send: user query + list of tools → Claude
2. Claude responds:
   - stop_reason="tool_use"  → Claude wants to call a tool
   - stop_reason="end_turn"  → Claude has the final answer
3. If tool_use:
   a. Execute the Python function
   b. Send tool result back to Claude
   c. Go to step 2
4. Extract text from end_turn response → return as answer
```

## Depends On
T01 (tool functions)

## File to Create

### `src/tools_agent/schemas.py`

```python
from pydantic import BaseModel


class AgentQuery(BaseModel):
    query: str      # What the member wants to know


class AgentResponse(BaseModel):
    answer: str             # Claude's final plain-English answer
    tools_called: list[str] # Names of tools Claude called (for transparency)
```

### `src/tools_agent/agent.py`

```python
import json
import logging
import anthropic
from src.tools_agent.tools import check_claim_status, search_providers, check_coverage

logger = logging.getLogger(__name__)

# ── Anthropic client ──────────────────────────────────────────────────────────
_client = anthropic.Anthropic()
MODEL   = "claude-sonnet-4-6"

# ── Tool registry — maps name → Python function ───────────────────────────────
_TOOL_FUNCTIONS = {
    "check_claim_status": check_claim_status,
    "search_providers":   search_providers,
    "check_coverage":     check_coverage,
}

# ── Tool schemas — tells Claude what tools are available and their parameters ─
TOOLS = [
    {
        "name": "check_claim_status",
        "description": (
            "Look up the status of a health insurance claim by its ID. "
            "Use this when the member asks about a specific claim (e.g. 'What happened to CLM-12345?')."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "claim_id":  {"type": "string", "description": "The claim ID (e.g. CLM-FE7D8B3C)"},
                "member_id": {"type": "string", "description": "The member email address"},
            },
            "required": ["claim_id", "member_id"],
        },
    },
    {
        "name": "search_providers",
        "description": (
            "Search for in-network healthcare providers by specialty and location. "
            "Use this when the member asks 'find a doctor', 'is my doctor in-network', "
            "or 'who can I see for [specialty]'."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "specialty": {"type": "string", "description": "Medical specialty (e.g. Cardiology, Pediatrics)"},
                "location":  {"type": "string", "description": "City and state (e.g. Austin TX)"},
            },
            "required": ["specialty", "location"],
        },
    },
    {
        "name": "check_coverage",
        "description": (
            "Check if a healthcare service type is covered and what cost-sharing applies. "
            "Use this when the member asks 'is X covered?', 'what is my copay for Y?', "
            "or 'do I need to pay a deductible for Z?'."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "service_type": {
                    "type": "string",
                    "description": "Type of service (e.g. physical therapy, emergency, dental, pharmacy)",
                },
            },
            "required": ["service_type"],
        },
    },
]

SYSTEM_PROMPT = """You are a helpful health insurance assistant for myHealthPlan.
You have access to tools that let you look up real claim data, find providers, and check coverage.

Rules:
- Always use a tool to look up facts — never guess claim status, coverage, or provider info.
- If a tool returns no data, tell the member honestly and suggest they contact member services.
- Give clear, plain-English answers. No jargon.
- If the member asks about a claim, you need their claim ID and will use their member email as member_id.
"""


def _execute_tool(tool_name: str, tool_input: dict, member_id: str) -> str:
    """Call the Python function for a tool and return the result as a JSON string."""
    fn = _TOOL_FUNCTIONS.get(tool_name)
    if fn is None:
        return json.dumps({"error": f"Unknown tool: {tool_name}"})

    # Inject member_id for claim lookups so Claude doesn't need to ask for it
    if tool_name == "check_claim_status" and "member_id" not in tool_input:
        tool_input = {**tool_input, "member_id": member_id}

    try:
        result = fn(**tool_input)
        logger.info("Tool '%s' called with %s → %s", tool_name, tool_input, result)
        return json.dumps(result)
    except Exception as exc:
        logger.error("Tool '%s' raised exception: %s", tool_name, exc)
        return json.dumps({"error": str(exc)})


def run_agent(query: str, member_id: str) -> dict:
    """
    Run the Claude tool_use loop for a member query.

    Returns:
        {"answer": "...", "tools_called": ["check_claim_status", ...]}
    """
    messages = [{"role": "user", "content": query}]
    tools_called: list[str] = []
    max_iterations = 5  # safety limit on tool call rounds

    for _ in range(max_iterations):
        response = _client.messages.create(
            model=MODEL,
            max_tokens=1024,
            system=SYSTEM_PROMPT,
            tools=TOOLS,
            messages=messages,
        )

        logger.info("Claude stop_reason: %s", response.stop_reason)

        # ── Claude has the final answer ────────────────────────────────────────
        if response.stop_reason == "end_turn":
            answer = next(
                (block.text for block in response.content if hasattr(block, "text")),
                "I was unable to generate a response.",
            )
            return {"answer": answer, "tools_called": tools_called}

        # ── Claude wants to call tools ─────────────────────────────────────────
        if response.stop_reason == "tool_use":
            # Add Claude's response (containing tool_use blocks) to message history
            messages.append({"role": "assistant", "content": response.content})

            # Execute each tool call and collect results
            tool_results = []
            for block in response.content:
                if block.type == "tool_use":
                    tools_called.append(block.name)
                    result_str = _execute_tool(block.name, dict(block.input), member_id)
                    tool_results.append({
                        "type":        "tool_result",
                        "tool_use_id": block.id,
                        "content":     result_str,
                    })

            # Send tool results back to Claude
            messages.append({"role": "user", "content": tool_results})

        else:
            # Unexpected stop reason
            break

    return {
        "answer": "I was unable to complete your request. Please try again.",
        "tools_called": tools_called,
    }
```

## Key Learning Notes
- `TOOLS` list — JSON schema that tells Claude what each tool does and what parameters it takes.
- `stop_reason == "tool_use"` — Claude is NOT done; it wants to call a function.
- `stop_reason == "end_turn"` — Claude has the final answer.
- The loop: send query → get tool call → execute → send result → get answer.
- `member_id` is injected automatically so Claude doesn't have to ask the member for their email.

## Acceptance Criteria
- [ ] `from src.tools_agent.agent import run_agent` imports without error.
- [ ] `run_agent("what's the status of CLM-FE7D8B3C", "jane@example.com")` returns `{"answer": "...", "tools_called": ["check_claim_status"]}`.
- [ ] `run_agent("is dental covered?", "jane@example.com")` calls `check_coverage`.
- [ ] `run_agent("find a cardiologist in Austin TX", "jane@example.com")` calls `search_providers`.

## Agent Prompt
> Read `specs/06_tools_agent/skill.md` for project conventions.
> Create `src/tools_agent/schemas.py` and `src/tools_agent/agent.py` exactly as specified.
> Do not modify any other files.
