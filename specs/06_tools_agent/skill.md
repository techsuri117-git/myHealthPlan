# Skill: Feature 06 — Tools Agent + MCP Server

## What You Are Building
A Claude agent that uses tool_use (function calling) to answer health insurance
questions by calling Python functions that read real data. A separate MCP server
exposes the same tools via the Model Context Protocol.

## Goal
Learn Claude tool_use at the Anthropic SDK level, multi-tool orchestration,
and MCP server creation — all wired into the existing FastAPI app.

## Source of Truth
- Feature spec: `features/06_tools_and_mcp.feature`
- Do NOT add endpoints or behaviors not in the spec.

## Tech Stack
| Concern | Tool |
|---------|------|
| LLM + tool_use | Anthropic SDK (`anthropic` package) directly — NOT LangChain |
| Tool functions | Plain Python functions in `src/tools_agent/tools.py` |
| MCP server | `mcp` package — FastMCP class |
| API framework | FastAPI (already set up in `src/main.py`) |
| Auth | JWT via existing `get_current_user` dependency |
| Data | `data/claims.json` for real claims; in-memory mock for providers/coverage |

## Project Layout — New Files to Create
```
src/
  tools_agent/
    __init__.py
    tools.py        ← Python tool functions (claim lookup, provider search, coverage)
    agent.py        ← Claude tool_use loop using Anthropic SDK
    mcp_server.py   ← FastMCP server exposing the same tools (run separately)
    router.py       ← FastAPI POST /agent/query endpoint
    schemas.py      ← Pydantic request/response models
```

## Existing File to Update
- `src/main.py` — register the agent router

## Tool_Use Flow (how Claude calls tools)
```
1. Send user query to Claude with tools list
2. Claude responds with stop_reason="tool_use" and tool call blocks
3. Execute the tool function (Python)
4. Send tool result back to Claude
5. Claude responds with stop_reason="end_turn" and final answer
6. Return the answer
```

## Coding Conventions
- Use `anthropic.Anthropic()` client directly — shows how tool_use works at API level.
- Tool functions are plain Python — no async, no LangChain.
- FastMCP uses `@mcp.tool()` decorator — same functions reused.
- All existing Feature 01/02/03 conventions apply.
- Never mock tools returning fake status — tools read real data.

## Environment Variables
```
ANTHROPIC_API_KEY=<already set>
```

## What the Agent Must NOT Do
- Do not use LangChain agents or AgentExecutor for this feature — use raw Anthropic SDK.
- Do not add streaming — simple request/response only.
- Do not connect to DynamoDB or external APIs — use local data files and mocks.
- Do not add endpoints not in the spec.
