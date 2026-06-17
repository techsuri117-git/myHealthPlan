# Spec: Feature 06 — Claim Assistant Agent with Tools + MCP

## What Gets Built
A Claude-powered agent that uses **tool_use** (function calling) to answer
member questions by looking up real claim data, provider lists, and coverage rules.
A separate **MCP server** exposes the same tools via the Model Context Protocol
so any MCP-compatible client (Claude Desktop, other agents) can use them.

## Key Learning Goals
| Concept | Where you'll see it |
|---------|-------------------|
| Claude tool_use (function calling) | `agent.py` — Anthropic SDK messages loop |
| Tool definition with JSON schema | `agent.py` — `TOOLS` list |
| Multi-tool orchestration | Agent loop handles multiple tool calls in one turn |
| MCP server (Model Context Protocol) | `mcp_server.py` — FastMCP |
| MCP vs REST tools | MCP = plug-in protocol; tools = Python functions you write |

## Architecture

```
Member question
      ↓
POST /agent/query        ← FastAPI router (T04)
      ↓
run_agent(query)         ← agent.py (T03)
      ↓
Claude claude-sonnet-4-6 with tools bound
      ↓
  tool_use? ─── Yes ──→ call Python function  ← tools.py (T01)
      ↓                    ↓
   end_turn ←── result sent back to Claude
      ↓
  plain English answer returned
```

MCP server (separate process):
```
python -m src.tools_agent.mcp_server
```
Exposes the same 3 tools via stdio MCP protocol — connectable from
Claude Desktop or any MCP-compatible client.

## Tools Provided
| Tool | Data source | What it returns |
|------|-------------|-----------------|
| `check_claim_status` | `data/claims.json` | Claim status, dates, amounts |
| `search_providers` | In-memory mock list | In-network providers by specialty + location |
| `check_coverage` | In-memory mock table | Copay, deductible, coverage % |

## Task Dependency Order
```
T01 (tools)
  │
  └── T02 (MCP server wraps T01 tools)
        │
        └── T03 (agent uses T01 tools with Claude tool_use)
              │
              └── T04 (router calls T03 agent)
                    │
                    └── T05 (BDD tests)
```

## API Endpoint
```
POST /agent/query
Body: { "query": "What is the status of claim CLM-FE7D8B3C?" }
Response: { "answer": "...", "tools_called": ["check_claim_status"] }
```

## Run the Pipeline
```bash
python run_pipeline_tools_agent.py
```

## Verify
```bash
pytest tests/step_defs/test_tools_agent_steps.py -v
uvicorn src.main:app --reload
# Test at http://localhost:8000/docs → POST /agent/query
```

## Run MCP Server (optional — for Claude Desktop integration)
```bash
python -m src.tools_agent.mcp_server
```
