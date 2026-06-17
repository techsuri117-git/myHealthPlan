"""
Code generation pipeline for Feature 09 — React Chat UI.

Usage:
  python run_pipeline_react_chat.py

Generates:
  frontend/src/services/chatService.js      ← fetch() calls to chat API
  frontend/src/components/ChatMessage.jsx   ← single message bubble
  frontend/src/components/ChatWindow.jsx    ← scrollable message list
  frontend/src/components/ChatPage.jsx      ← session management + input
  frontend/src/App.jsx                      ← updated with nav tabs
  frontend/src/App.css                      ← updated with chat styles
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
    "T01_chat_service",  # fetch() calls to /chat/sessions endpoints
    "T02_chat_message",  # message bubble component + CSS
    "T03_chat_window",   # scrollable message list + auto-scroll + CSS
    "T04_chat_page",     # session management, input form, loading state + CSS
    "T05_app_update",    # App.jsx nav bar + ChatPage wiring + CSS
]


def main():
    if not os.getenv("ANTHROPIC_API_KEY"):
        raise RuntimeError("ANTHROPIC_API_KEY is not set.")

    logger.info("=" * 60)
    logger.info("myHealthPlan — React Chat UI Pipeline (Feature 09)")
    logger.info("Tasks to run: %d", len(TASK_ORDER))
    logger.info("=" * 60)

    graph = build_graph()

    initial_state = {
        "specs_dir":         "specs/09_react_chat/tasks",
        "skill_file":        "specs/09_react_chat/skill.md",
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
