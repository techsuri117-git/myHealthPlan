# T04 — FastAPI Router

## Purpose
One FastAPI endpoint: `POST /agent/query`.
Member sends a question; the agent uses tools and returns a plain-English answer.

## Depends On
T01–T03

## Feature Scenarios Enabled
All scenarios.

## Files to Create

### `src/tools_agent/router.py`

```python
import logging
from fastapi import APIRouter, Depends
from src.auth.dependencies import get_current_user
from src.tools_agent.agent import run_agent
from src.tools_agent.schemas import AgentQuery, AgentResponse

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/agent", tags=["agent"])


@router.post("/query", response_model=AgentResponse)
def query_agent(
    body: AgentQuery,
    current_user: dict = Depends(get_current_user),
):
    """
    POST /agent/query

    Ask the AI agent a question about your claims, coverage, or providers.
    The agent uses tools to look up real data before answering.

    Example queries:
    - "What is the status of claim CLM-FE7D8B3C?"
    - "Is physical therapy covered under my plan?"
    - "Find cardiologists in Austin TX"
    """
    member_id = current_user["sub"]
    logger.info("Agent query from %s: %s", member_id, body.query)

    result = run_agent(query=body.query, member_id=member_id)

    logger.info(
        "Agent answered. Tools called: %s", result["tools_called"]
    )
    return AgentResponse(
        answer=result["answer"],
        tools_called=result["tools_called"],
    )
```

### Update `src/main.py`
Add this import and router registration:
```python
from src.tools_agent.router import router as agent_router
app.include_router(agent_router)
```

## Acceptance Criteria
- [ ] `POST /agent/query` with a valid JWT returns 200 with `answer` and `tools_called`.
- [ ] `POST /agent/query` without a JWT returns 401.
- [ ] Response schema matches `AgentResponse` (answer: str, tools_called: list[str]).

## Agent Prompt
> Read `specs/06_tools_agent/skill.md` for project conventions.
> Create `src/tools_agent/router.py` exactly as specified.
> Update `src/main.py` to register the agent router.
> Output the complete updated `src/main.py`.
> Do not modify any other files.
