"""
LangGraph nodes for the code generation pipeline.

Each function:
  - receives the full CodeGenState
  - returns a dict with only the keys it wants to update
  - is automatically traced by LangSmith (no extra code needed)

Node execution order:
  load_skill → pick_task → generate_code → write_files → [loop or end]
"""
import logging
import re
from pathlib import Path

from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage, SystemMessage

from pipeline.prompts import SYSTEM_PROMPT, TASK_PROMPT
from pipeline.state import CodeGenState

logger = logging.getLogger(__name__)

# Defaults — overridden by values in state (set in the run script)
_DEFAULT_SPECS_DIR  = "specs/01_member_login/tasks"
_DEFAULT_SKILL_FILE = "specs/01_member_login/skill.md"

# One shared LLM instance — temperature=0 for deterministic code output
llm = ChatAnthropic(
    model="claude-sonnet-4-6",
    temperature=0,
    max_tokens=8192,
)


# ── Node 1 ──────────────────────────────────────────────────────────────────

def load_skill(state: CodeGenState) -> dict:
    """Read skill.md once and store it in state for all subsequent tasks."""
    skill_file = Path(state.get("skill_file", _DEFAULT_SKILL_FILE))
    skill_context = skill_file.read_text()
    logger.info("Skill context loaded — %d chars", len(skill_context))
    return {"skill_context": skill_context}


# ── Node 2 ──────────────────────────────────────────────────────────────────

def pick_task(state: CodeGenState) -> dict:
    """
    Pop the first task ID from the queue.
    Read its .md file from the specs directory.
    """
    queue     = state["task_queue"]
    task_id   = queue[0]        # peek at head
    remaining = queue[1:]       # everything after

    specs_dir = Path(state.get("specs_dir", _DEFAULT_SPECS_DIR))
    task_file = specs_dir / f"{task_id}.md"
    task_spec = task_file.read_text()

    logger.info("▶ Starting task: %s", task_id)
    return {
        "task_queue":        remaining,
        "current_task_id":   task_id,
        "current_task_spec": task_spec,
    }


# ── Node 3 ──────────────────────────────────────────────────────────────────

def generate_code(state: CodeGenState) -> dict:
    """
    Send skill context + task spec to Claude.
    Store the raw response text for the next node to parse.
    LangSmith automatically traces this LLM call.
    """
    prompt = TASK_PROMPT.format(
        skill_context=state["skill_context"],
        task_spec=state["current_task_spec"],
    )
    messages = [
        SystemMessage(content=SYSTEM_PROMPT),
        HumanMessage(content=prompt),
    ]

    response = llm.invoke(messages)

    logger.info(
        "✓ Code generated for %s — %d chars",
        state["current_task_id"],
        len(response.content),
    )
    return {"current_response": response.content}


# ── Node 4 ──────────────────────────────────────────────────────────────────

def write_files(state: CodeGenState) -> dict:
    """
    Parse ### FILE: blocks from Claude's response.
    Write each file to disk, creating parent directories as needed.
    """
    response = state["current_response"]
    task_id  = state["current_task_id"]

    # Match:  ### FILE: some/path.py\n```<lang>\n<code>\n```
    pattern = r"### FILE: (.+?)\n```[a-z]*\n(.*?)```"
    matches = re.findall(pattern, response, re.DOTALL)

    written = []
    errors  = []

    for raw_path, code in matches:
        file_path = raw_path.strip()
        path      = Path(file_path)
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(code)
            written.append(file_path)
            logger.info("  wrote: %s", file_path)
        except Exception as exc:
            msg = f"[{task_id}] failed to write {file_path}: {exc}"
            errors.append(msg)
            logger.error(msg)

    if not matches:
        msg = f"[{task_id}] WARNING — no FILE blocks found in Claude response"
        errors.append(msg)
        logger.warning(msg)

    return {
        "completed_tasks": state["completed_tasks"] + [task_id],
        "written_files":   state["written_files"]   + written,
        "errors":          state["errors"]           + errors,
    }


# ── Conditional edge ─────────────────────────────────────────────────────────

def should_continue(state: CodeGenState) -> str:
    """
    Called after write_files.
    Returns the name of the next node:
      "pick_task" — more tasks remain in the queue
      "done"      — queue is empty, end the graph
    """
    if state["task_queue"]:
        logger.info("Queue remaining: %s", state["task_queue"])
        return "pick_task"
    logger.info("All tasks complete.")
    return "done"
