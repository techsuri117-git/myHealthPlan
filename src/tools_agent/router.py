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
