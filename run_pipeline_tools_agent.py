"""
Code generation pipeline for Feature 06 — Claim Assistant Agent with Tools + MCP.

Usage:
  python run_pipeline_tools_agent.py

Generates:
  src/tools_agent/tools.py        ← Python tool functions (claim lookup, providers, coverage)
  src/tools_agent/agent.py        ← Claude tool_use loop (Anthropic SDK)
  src/tools_agent/schemas.py      ← Pydantic models
  src/tools_agent/mcp_server.py   ← FastMCP server (run separately for Claude Desktop)
  src/tools_agent/router.py       ← FastAPI POST /agent/query endpoint
  tests/features/tools_agent.feature
  tests/step_defs/test_tools_agent_steps.py
"""
import logging
import os

from dotenv import load_dotenv

load_dotenv()

from pipeline.graph import build_graph  # noqa: E402

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  [%(levelname)s]  %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)

TASK_ORDER = [
    "T01_tools",       # Python tool functions + __init__.py
    "T02_mcp_server",  # FastMCP server wrapping the tools
    "T03_agent",       # Claude tool_use loop using Anthropic SDK + schemas
    "T04_router",      # FastAPI POST /agent/query + update src/main.py
    "T05_bdd_tests",   # pytest-bdd tests — run_agent mocked
]


def main():
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    logger.info("=" * 60)
    logger.info("myHealthPlan — Tools Agent Pipeline (Feature 06)")
    logger.info("Tasks to run: %d", len(TASK_ORDER))
    logger.info("=" * 60)

    graph = build_graph()

    initial_state = {
        "specs_dir":         "specs/06_tools_agent/tasks",
        "skill_file":        "specs/06_tools_agent/skill.md",
        "skill_context":     "",
        "task_queue":        TASK_ORDER,
        "current_task_id":   "",
        "current_task_spec": "",
        "current_response":  "",
        "completed_tasks":   [],
        "written_files":     [],
        "errors":            [],
    }

    final_state = graph.invoke(initial_state)

    print()
    print("=" * 60)
    print("PIPELINE COMPLETE")
    print("=" * 60)
    print(f"Tasks completed : {len(final_state['completed_tasks'])} / {len(TASK_ORDER)}")
    print(f"Files written   : {len(final_state['written_files'])}")
    print(f"Errors          : {len(final_state['errors'])}")

    if final_state["written_files"]:
        print("\nGenerated files:")
        for f in final_state["written_files"]:
            print(f"  ✓  {f}")

    if final_state["errors"]:
        print("\nErrors:")
        for e in final_state["errors"]:
            print(f"  ✗  {e}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
