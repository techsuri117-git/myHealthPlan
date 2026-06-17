"""
LangGraph state for the code generation pipeline.

Each node receives the full state dict and returns only the keys it changes.
LangGraph merges the returned dict back into state automatically.
"""
from typing import TypedDict


class CodeGenState(TypedDict):
    # Which feature spec to use — set in the run script, not hardcoded
    specs_dir: str   # e.g. "specs/01_member_login/tasks"
    skill_file: str  # e.g. "specs/01_member_login/skill.md"

    # Loaded once at the start — shared across all tasks
    skill_context: str

    # Queue of task IDs remaining to process (shrinks each loop)
    task_queue: list[str]

    # Current task being processed
    current_task_id: str
    current_task_spec: str

    # Claude's raw response for the current task
    current_response: str

    # Accumulated results across all tasks
    completed_tasks: list[str]
    written_files: list[str]
    errors: list[str]
