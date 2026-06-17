"""
Code generation pipeline for Feature 07 — React Login Page.

Usage:
  python run_pipeline_react.py

Generates the React frontend in frontend/ and updates src/main.py with CORS.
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
    "T01_scaffold",       # Vite + React project structure
    "T02_token_storage",  # localStorage helpers
    "T03_auth_service",   # fetch() calls to FastAPI
    "T04_login_form",     # LoginForm component
    "T05_claims_page",    # ClaimsPage component
    "T06_app_component",  # App root + CSS
    "T07_cors_backend",   # Add CORS to FastAPI
]


def main():
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    logger.info("=" * 60)
    logger.info("myHealthPlan — React Frontend Pipeline")
    logger.info("Tasks to run: %d", len(TASK_ORDER))
    logger.info("=" * 60)

    graph = build_graph()

    initial_state = {
        "specs_dir":         "specs/07_react_login/tasks",
        "skill_file":        "specs/07_react_login/skill.md",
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
