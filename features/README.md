# myHealthPlan — Feature Specs

6 features, each teaching one concrete AI/cloud concept.

## Feature Map

| # | Feature | What you learn | Scenarios |
|---|---------|----------------|-----------|
| 01 | [member_login.feature](01_member_login.feature) | FastAPI + JWT + DynamoDB | 3 |
| 02 | [submit_claim_webform.feature](02_submit_claim_webform.feature) | FastAPI POST + Pydantic + DynamoDB write | 3 |
| 03 | [submit_claim_ai_chat.feature](03_submit_claim_ai_chat.feature) | LangChain + LangGraph + Claude Agent SDK | 4 |
| 04 | [claim_status.feature](04_claim_status.feature) | FastAPI GET + DynamoDB read | 3 |
| 05 | [agentic_deploy.feature](05_agentic_deploy.feature) | LangGraph agent for CI/CD, conditional edges, rollback | 4 |
| 06 | [tools_and_mcp.feature](06_tools_and_mcp.feature) | Claude tool_use, @tool decorator, MCP servers | 5 |

## Core Concept Map

```
LangChain          — prompt templates, @tool decorator, LLM calls
     ↓
LangGraph          — multi-node pipelines with conditional edges (features 03 + 05)
     ↓
Claude Agent SDK   — the LLM that reasons and decides which tools to call
     ↓
Tools              — Python functions Claude can call (feature 06)
     ↓
MCP Servers        — plug-in data sources (DynamoDB, GitHub, CloudWatch) (feature 06)
     ↓
AWS Serverless     — Lambda + API Gateway + DynamoDB (features 01–04)
     ↓
Agentic Deploy     — LangGraph agent manages the whole deploy + rollback (feature 05)
```

## LangGraph Node Map — Feature 03 (AI Chat Claim)

```
[START] → greeting_node → question_node → extract_node
                               ↑                ↓
                               └── (loop) ───── ┘
                                        ↓ (all fields collected)
                               summary_node → submit_node → [END]
```

## LangGraph Node Map — Feature 05 (Agentic Deploy)

```
[START] → test_node ──── FAIL ──→ diagnose_node → [END, no deploy]
               ↓ PASS
          build_node → deploy_node → verify_node ── FAIL ──→ rollback_node → [END]
                                           ↓ PASS
                                      notify_node → [END]
```

## Tools vs MCP (Feature 06 summary)

| | Tools | MCP Servers |
|---|---|---|
| What it is | Python functions you write with `@tool` | External server Claude connects to |
| Example | `check_provider_network(npi)` | DynamoDB MCP, GitHub MCP, CloudWatch MCP |
| When to use | Custom business logic | Reading from external systems without writing REST code |
| Defined by | You, in your codebase | You run an MCP server; Claude discovers its capabilities |

## Build Order

```
01 → 02 → 04   (working API in AWS Lambda)
       ↓
      03        (add LangGraph AI chat pipeline)
       ↓
      06        (add tools + MCP to the chat agent)
       ↓
      05        (replace manual deploy with agentic deploy)
```
