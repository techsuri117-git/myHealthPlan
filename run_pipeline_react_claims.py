"""
Code generation pipeline for Feature 08 — React Claim Form.

Usage:
  python run_pipeline_react_claims.py

Adds claim form and claims list to the existing React frontend.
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
    "T01_claims_service",  # fetch() calls to POST /claims and GET /claims
    "T02_claim_form",      # ClaimForm component with 4 fields
    "T03_claims_list",     # ClaimsList component — table of claims
    "T04_claims_page",     # ClaimsPage container + CSS update
]


def main():
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    logger.info("=" * 60)
    logger.info("myHealthPlan — React Claims Pipeline")
    logger.info("Tasks to run: %d", len(TASK_ORDER))
    logger.info("=" * 60)

    graph = build_graph()

    initial_state = {
        "specs_dir":         "specs/08_react_claims/tasks",
        "skill_file":        "specs/08_react_claims/skill.md",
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
