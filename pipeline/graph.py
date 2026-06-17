"""
LangGraph graph assembly for the code generation pipeline.

Graph shape:

  [START]
     │
  load_skill          ← reads skill.md once
     │
  pick_task  ◄────────────────────┐
     │                            │  (loop back if queue not empty)
  generate_code                   │
     │                            │
  write_files ── should_continue ─┤
                       │
                      [END]  (when queue is empty)

LangSmith tracing is enabled automatically when these env vars are set:
  LANGCHAIN_TRACING_V2=true
  LANGCHAIN_API_KEY=<your key>
  LANGCHAIN_PROJECT=myHealthPlan-login
"""
from langgraph.graph import END, StateGraph

from pipeline.nodes import (
    generate_code,
    load_skill,
    pick_task,
    should_continue,
    write_files,
)
from pipeline.state import CodeGenState


def build_graph():
    """Compile and return the LangGraph code generation pipeline."""
    graph = StateGraph(CodeGenState)

    # ── Register nodes ───────────────────────────────────────────────────────
    graph.add_node("load_skill",    load_skill)
    graph.add_node("pick_task",     pick_task)
    graph.add_node("generate_code", generate_code)
    graph.add_node("write_files",   write_files)

    # ── Wire edges ───────────────────────────────────────────────────────────
    graph.set_entry_point("load_skill")

    graph.add_edge("load_skill",    "pick_task")
    graph.add_edge("pick_task",     "generate_code")
    graph.add_edge("generate_code", "write_files")

    # Conditional: loop back to pick_task OR end
    graph.add_conditional_edges(
        "write_files",
        should_continue,
        {
            "pick_task": "pick_task",
            "done":      END,
        },
    )

    return graph.compile()
