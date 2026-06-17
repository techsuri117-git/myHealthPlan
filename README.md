# myHealthPlan

An AI-native health insurance platform built as a personal learning project for LangChain, LangGraph, Claude Agent SDK, and LangSmith.

---

## What This Project Teaches

| Concept | Where you see it |
|---------|-----------------|
| LangGraph multi-node pipelines | `pipeline/` — code generation agent |
| Claude tool_use (function calling) | `src/tools_agent/agent.py` |
| LangChain ChatPromptTemplate | `src/chat/prompts.py` |
| MCP server (Model Context Protocol) | `src/tools_agent/mcp_server.py` |
| FastAPI + JWT auth | `src/auth/` |
| BDD testing with pytest-bdd | `tests/` |
| React + Vite frontend | `frontend/` |
| Spec-driven development | `specs/` + `features/` |

---

## Spec-Driven Development

This project follows a strict **spec-driven development** workflow — no vibe coding.

```
features/          ← BDD feature files (what the system does)
    ↓
specs/             ← Task specs (how each piece is built)
    ↓
run_pipeline_*.py  ← LangGraph pipeline reads specs → generates code
    ↓
src/               ← Generated + hand-crafted application code
    ↓
tests/             ← BDD tests verify each feature
```

### Why spec-driven?
- Every feature starts as a `.feature` file (plain English, no code)
- Task specs give Claude precise instructions for each file
- The pipeline generates code — you review and run tests
- Traceable: every file can be traced back to a spec

---

## Features Built

| # | Feature | Backend | Frontend |
|---|---------|---------|---------|
| 01 | Member Login | `POST /auth/login` (JWT) | React login form |
| 02 | Submit Claim (webform) | `POST /claims` | React claim form |
| 03 | AI Chat Agent | `POST /chat/sessions` | React chat UI |
| 06 | Tools Agent + MCP | `POST /agent/query` | — |

---

## Tech Stack

**Backend**
- Python 3.11.9
- FastAPI + Uvicorn
- Anthropic Claude SDK (`claude-sonnet-4-6`)
- LangGraph (pipeline orchestration)
- LangChain + LangSmith (tracing)
- MCP — Model Context Protocol (`mcp` package)

**Frontend**
- React 18 + Vite
- Plain JavaScript (no TypeScript)
- fetch() API — no Axios

**Infrastructure** *(planned)*
- AWS (Lambda, API Gateway, DynamoDB, ECS, CDK)
- Terraform
- GitHub Actions CI/CD
- Kubernetes

---

## Project Structure

```
myHealthPlan/
├── features/               # BDD feature files (.feature)
├── specs/                  # Task specs per feature (Markdown)
│   ├── 01_member_login/
│   ├── 02_submit_claim/
│   ├── 03_ai_chat/
│   ├── 06_tools_agent/
│   └── 09_react_chat/
├── pipeline/               # LangGraph code generation pipeline
│   ├── nodes.py
│   ├── graph.py
│   └── prompts.py
├── src/                    # FastAPI application
│   ├── auth/               # JWT login
│   ├── claims/             # Claims CRUD
│   ├── chat/               # AI chat agent (LangGraph)
│   └── tools_agent/        # Claude tool_use + MCP server
├── frontend/               # React + Vite app
│   └── src/
│       ├── components/     # LoginForm, ClaimsPage, ChatPage
│       └── services/       # authService, claimsService, chatService
├── tests/                  # pytest-bdd tests
│   ├── features/
│   └── step_defs/
├── data/                   # Local JSON storage (dev only)
├── run_pipeline_*.py       # Pipeline runners per feature
└── requirements.txt
```

---

## Prerequisites

- Python 3.11.9 via [pyenv](https://github.com/pyenv/pyenv)
- Node.js 18+ and npm
- An [Anthropic API key](https://console.anthropic.com/)
- A [LangSmith API key](https://smith.langchain.com/) *(optional but recommended)*

---

## Setup

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/myHealthPlan.git
cd myHealthPlan
```

### 2. Set up Python environment

```bash
# Install pyenv if you don't have it
brew install pyenv

# Install Python 3.11.9
pyenv install 3.11.9

# Create a virtualenv (name it anything you like)
pyenv virtualenv 3.11.9 ai-shared
pyenv activate ai-shared

# Install all dependencies (app + pipeline + tests)
pip install -r requirements.txt
```

**What gets installed:**

| Package | Purpose |
|---------|---------|
| `fastapi` + `uvicorn` | REST API framework + server |
| `pydantic` + `python-jose` | Data validation + JWT auth |
| `anthropic` | Anthropic SDK for Claude API |
| `langchain-anthropic` + `langchain-core` | LangChain wrappers for Claude |
| `langgraph` | Multi-node agent pipeline orchestration |
| `langsmith` | LLM call tracing and observability |
| `mcp` | Model Context Protocol server |
| `filelock` | Safe concurrent writes to claims.json |
| `pytest` + `pytest-bdd` | BDD test framework |
| `httpx` | HTTP client used by tests |

### 3. Set up environment variables

Copy the example file and fill in your keys:

```bash
cp .env.example .env
```

Edit `.env`:

```env
# Required — get from https://console.anthropic.com/
ANTHROPIC_API_KEY=sk-ant-...

# Optional — get from https://smith.langchain.com/ (free account)
# Enables LangSmith tracing so you can see every LLM call
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=ls__...
LANGCHAIN_PROJECT=myHealthPlan

# JWT config — change the secret to any long random string
JWT_SECRET=change-me-to-a-long-random-string
JWT_ALGORITHM=HS256
JWT_EXPIRE_MINUTES=60
```

**How to get your Anthropic API key:**
1. Go to [console.anthropic.com](https://console.anthropic.com/)
2. Sign in → API Keys → Create Key
3. Copy and paste into `.env`

**How to get your LangSmith API key:**
1. Go to [smith.langchain.com](https://smith.langchain.com/)
2. Sign up free → Settings → API Keys → Create API Key
3. Choose **Personal Access Key** type
4. Copy and paste into `.env`

### 4. Set up the React frontend

```bash
cd frontend
npm install
cd ..
```

---

## Running the App

### Start the backend

```bash
pyenv activate ai-shared
uvicorn src.main:app --reload
```

API docs available at: `http://localhost:8000/docs`

### Start the frontend

```bash
cd frontend
npm run dev
```

App available at: `http://localhost:5173`

**Login credentials (dev):**
- Email: `jane@example.com`
- Password: `password123`

---

## Running the Tests

```bash
pyenv activate ai-shared
pytest tests/ -v
```

Expected: **14 tests passing** across 4 features.

---

## Running the Code Generation Pipeline

Each feature has its own pipeline script that reads the task specs and generates code using Claude:

```bash
# Feature 01 — Member Login
python run_pipeline.py

# Feature 03 — AI Chat Agent
python run_pipeline_ai_chat.py

# Feature 06 — Tools Agent + MCP
python run_pipeline_tools_agent.py

# Feature 09 — React Chat UI
python run_pipeline_react_chat.py
```

---

## Running the MCP Server

The MCP server exposes the tools via Model Context Protocol for use with Claude Desktop or other MCP clients:

```bash
python -m src.tools_agent.mcp_server
```

To connect to Claude Desktop, add to `~/Library/Application Support/Claude/claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "myHealthPlan": {
      "command": "python",
      "args": ["-m", "src.tools_agent.mcp_server"],
      "cwd": "/path/to/myHealthPlan"
    }
  }
}
```

---

## Compliance Notes

This project is designed with compliance in mind (HIPAA, SOC 2 Type II, State DOI):
- All AI pipelines maintain an audit trail via LangSmith
- JWT tokens expire after 60 minutes
- No PHI is stored in plaintext (dev uses JSON; production would use DynamoDB with encryption at rest)

---

## Roadmap

- [ ] GitHub Actions CI (auto-run tests on push)
- [ ] Docker + Kubernetes deployment
- [ ] AWS deployment (Lambda + API Gateway + DynamoDB)
- [ ] MCP server on AWS with SSE transport
- [ ] React chat UI improvements
