"""
🐍 Python Langchain — Runnable Learning Lab

Run: python -X utf8 langchain_example.py
Python: 3.11+

Topics:
01. Prompt templates and local runnable functions
02. Batch and parallel execution without a model API

LangChain core runnables composable pipeline dete hain. Demo local functions use karta hai; LLM provider/key required nahi.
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
# 01. PROMPT TEMPLATES AND LOCAL RUNNABLE FUNCTIONS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Prompt templates and local runnable functions')
    from langchain_core.prompts import PromptTemplate
    from langchain_core.runnables import RunnableLambda
    prompt = PromptTemplate.from_template("Explain {topic} briefly")
    chain = prompt | RunnableLambda(lambda value: value.to_string().upper())
    print(chain.invoke({"topic": "Python generators"}))


# ============================================================
# 02. BATCH AND PARALLEL EXECUTION WITHOUT A MODEL API
# ============================================================

def demo_02() -> None:
    section('02 🧪 Batch and parallel execution without a model API')
    from langchain_core.runnables import RunnableLambda, RunnableParallel
    length = RunnableLambda(len)
    pipeline = RunnableParallel(length=length, upper=RunnableLambda(str.upper))
    print(pipeline.invoke("Python"))
    print(length.batch(["Python", "OOP"]))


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
        print("Install: python -m pip install langchain-core")
        raise SystemExit(1) from error
