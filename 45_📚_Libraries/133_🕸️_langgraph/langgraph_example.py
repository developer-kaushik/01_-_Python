"""
🐍 Python Langgraph — Runnable Learning Lab

Run: python -X utf8 langgraph_example.py
Python: 3.11+

Topics:
01. Build a typed state graph
02. Conditional routing without any LLM

StateGraph state updates nodes se merge karta hai. Routing pure local functions se hoti hai; model request ya external service nahi.
"""

from __future__ import annotations


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. BUILD A TYPED STATE GRAPH
# ============================================================

def demo_01() -> None:
    section('01 🧪 Build a typed state graph')
    from typing import TypedDict
    from langgraph.graph import StateGraph, START, END
    class State(TypedDict):
        topic: str
        result: str

    def summarize(state: State):
        return {"result": f"Practice {state['topic']} with runnable examples"}

    builder = StateGraph(State)
    builder.add_node("summarize", summarize)
    builder.add_edge(START, "summarize")
    builder.add_edge("summarize", END)
    graph = builder.compile()
    print(graph.invoke({"topic": "Python", "result": ""}))


# ============================================================
# 02. CONDITIONAL ROUTING WITHOUT ANY LLM
# ============================================================

def demo_02() -> None:
    section('02 🧪 Conditional routing without any LLM')
    from typing import TypedDict
    from langgraph.graph import StateGraph, START, END
    class State(TypedDict):
        score: int
        status: str

    builder = StateGraph(State)
    builder.add_node("passed", lambda state: {"status": "passed"})
    builder.add_node("practice", lambda state: {"status": "practice"})
    builder.add_conditional_edges(START, lambda state: "passed" if state["score"] >= 80 else "practice")
    builder.add_edge("passed", END)
    builder.add_edge("practice", END)
    graph = builder.compile()
    for score in [60, 95]:
        print(graph.invoke({"score": score, "status": ""}))


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()


if __name__ == "__main__":
    try:
        main()
    except ModuleNotFoundError as error:
        # Report the actual missing module, including optional dependencies.
        print(f"Missing module: {error.name}")
        print("Install: python -m pip install langgraph")
        raise SystemExit(1) from error
