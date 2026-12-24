"""
🐍 Python Pydantic — Runnable Learning Lab

Run: python -X utf8 pydantic_example.py
Python: 3.11+

Topics:
01. Validate and serialize a model
02. Structured validation errors

Pydantic v2 APIs use hote hain. Default validation some compatible types coerce karti hai; strict=True coercion restrict karta hai.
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
# 01. VALIDATE AND SERIALIZE A MODEL
# ============================================================

def demo_01() -> None:
    section('01 🧪 Validate and serialize a model')
    from pydantic import BaseModel, Field
    class Student(BaseModel):
        name: str
        score: int = Field(ge=0, le=100)

    student = Student(name="Asha", score="95")
    print(student.model_dump())
    print(student.model_dump_json())


# ============================================================
# 02. STRUCTURED VALIDATION ERRORS
# ============================================================

def demo_02() -> None:
    section('02 🧪 Structured validation errors')
    from pydantic import BaseModel, Field, ValidationError
    class Score(BaseModel):
        value: int = Field(ge=0, le=100)

    try:
        Score(value=150)
    except ValidationError as error:
        print(error.errors())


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
        print("Install: python -m pip install pydantic")
        raise SystemExit(1) from error
