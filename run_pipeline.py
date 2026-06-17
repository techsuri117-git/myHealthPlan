"""
Entry point for the myHealthPlan code generation pipeline.

Usage:
  python run_pipeline.py

What it does:
  1. Reads specs/01_member_login/skill.md  (agent context)
  2. Loops through T01–T09 task files in order
  3. Calls Claude for each task to generate code
  4. Writes generated files into src/ and tests/

Each LLM call is automatically traced in LangSmith when env vars are set.
See .env.example for required environment variables.
"""
import logging
import os

from dotenv import load_dotenv

load_dotenv()  # load .env before importing anything that reads env vars

from pipeline.graph import build_graph  # noqa: E402  (must be after load_dotenv)

# ── Logging setup ────────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s  [%(levelname)s]  %(name)s — %(message)s",
)
logger = logging.getLogger(__name__)

# ── Task execution order ─────────────────────────────────────────────────────
# Each entry maps to specs/01_member_login/tasks/<id>.md
# Dependencies are satisfied by this order — do not reorder.
TASK_ORDER = [
    "T01_scaffold",           # project structure + requirements.txt
    "T03_password_utils",     # hashlib helpers (T02 depends on this)
    "T02_user_store",         # hardcoded in-memory user store
    "T04_jwt_utils",          # JWT create/verify
    "T05_schemas",            # Pydantic request/response models
    "T06_login_endpoint",     # POST /auth/login (service + router)
    "T07_auth_middleware",    # Bearer token dependency
    "T08_protected_route",    # GET /claims stub (uses middleware)
    "T09_bdd_tests",          # pytest-bdd tests for all 3 scenarios
    # "T10_lambda_handler",   # Uncomment when AWS account is configured
]


def main():
    # Fail fast if the Anthropic key is missing
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY is not set. Add it to your .env file.")

    logger.info("=" * 60)
    logger.info("myHealthPlan — Code Generation Pipeline")
    logger.info("Tasks to run: %d", len(TASK_ORDER))
    logger.info("=" * 60)

    graph = build_graph()

    initial_state = {
        "specs_dir":         "specs/01_member_login/tasks",
        "skill_file":        "specs/01_member_login/skill.md",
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

    # ── Summary report ───────────────────────────────────────────────────────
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
        print("\nErrors (review these):")
        for e in final_state["errors"]:
            print(f"  ✗  {e}")
        raise SystemExit(1)


if __name__ == "__main__":
    main()
