# 🐍 Python Fundamentals

> 🎯 **Goal:** Python ko sirf syntax ke roop mein nahi, balki **objects, names, references, expressions, statements aur execution** ke mental model ke saath samajhna.

---

## 🗺️ Learning Map

| # | 🧠 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🐍 Python kya hai | Language, purpose & philosophy |
| 02 | ⚙️ Python kaise work karta hai | Source → Bytecode → Runtime |
| 03 | 🖥️ Python Execution | Script, REPL & interactive execution |
| 04 | 📄 Python Program | Basic program structure |
| 05 | ✍️ Statements | Instructions in Python |
| 06 | 🧱 Expressions | Evaluation & produced values |
| 07 | 📦 Objects | Python's object-centric model |
| 08 | 🏷️ Names | Names vs variables |
| 09 | 🔗 References | Name → Object relationship |
| 10 | 🧠 Dynamic Typing | Runtime type association |
| 11 | 📐 Indentation | Block structure |
| 12 | 📝 Comments | Comments & documentation basics |
| 13 | 🔤 Identifiers | Naming rules |
| 14 | 🔢 Literals | Values represented in source code |
| 15 | 🔀 Operators | Basic operations |
| 16 | 📥 Input | Reading user input |
| 17 | 📤 Output | Displaying data |
| 18 | 🧮 Evaluation | How expressions are evaluated |
| 19 | 🛑 Errors | Syntax vs runtime errors |
| 20 | 🧪 First Python Program | Combine the fundamentals |

---

# 🧠 01. Python Mental Model

The most important idea:

```text
📝 Python Source Code
        ↓
🧩 Statements + Expressions
        ↓
🧠 Objects
        ↓
🏷️ Names / References
        ↓
⚙️ Python Runtime
        ↓
📤 Result
```

Python is a **high-level, general-purpose programming language** designed for readable and expressive code.

### 🌍 Common Uses

```text
🐍 Python
│
├── 🌐 Web Development
├── 🤖 AI / Machine Learning
├── 📊 Data Science
├── ⚙️ Automation
├── 🧪 Testing
├── 🔬 Scientific Computing
├── 🖥️ Scripting
├── 🔐 Security
└── 🛠️ Backend Development
```

---

# 📦 02. Everything is an Object

A fundamental Python concept is that values are represented as **objects**.

```python
10
```

➡️ Integer object

```python
"Hello"
```

➡️ String object

```python
[1, 2, 3]
```

➡️ List object

```python
def greet():
    pass
```

➡️ Function object

This object model becomes extremely important when learning:

- 🔗 References
- 🧬 Data Types
- ⚙️ Functions
- 🏛️ OOP
- 🧠 Object Model
- 💾 Memory Management

---

# 🏷️ 03. Names vs Objects

Consider:

```python
x = 100
```

A useful mental model is:

```text
        ┌─────────────┐
x ─────►│     100     │
        │   object    │
        └─────────────┘
```

`x` is a **name** associated with an object.

Now:

```python
y = x
```

Conceptually:

```text
x ─────┐
       ├────► 100
y ─────┘
```

There are two names, but they can refer to the same object.

> 💡 This is why **assignment, identity and references** matter so much in Python.

---

# 🧬 04. Dynamic Typing

Python is dynamically typed.

```python
x = 10
```

```text
x ──► int object
```

Later:

```python
x = "Hello"
```

```text
x ──► str object
```

Later:

```python
x = [1, 2, 3]
```

```text
x ──► list object
```

The same name can refer to objects of different types at different times.

### 🔑 Remember

```text
❌ Name has a permanent type
✅ Object has a type
```

---

# 📐 05. Indentation

Python uses indentation to define blocks.

```python
if age >= 18:
    print("Adult")
```

Structure:

```text
if condition:
│
└── 📦 indented block
      │
      └── print()
```

Indentation is used throughout Python with constructs such as:

```text
🔀 if / elif / else
🔄 for / while
⚙️ def
🏛️ class
🚨 try / except / finally
🔗 with
🎯 match / case
```

---

# ✍️ 06. Statements

A statement represents an instruction or action in a Python program.

Examples:

```python
x = 10
```

```python
print(x)
```

```python
import math
```

Example program:

```python
name = "Kaushik"
age = 25

print(name)
print(age)
```

The program contains multiple statements.

---

# 🧮 07. Expressions

An expression is something Python can evaluate to produce a value.

### ➕ Arithmetic

```python
10 + 20
```

Result:

```text
30
```

### 🔀 Comparison

```python
age > 18
```

Result:

```text
True
```

### 🔤 Method Call

```python
name.upper()
```

Result:

```text
"KAUSHIK"
```

Mental model:

```text
🧮 Expression
      ↓
⚙️ Evaluation
      ↓
📦 Value
```

---

# 📝 08. Comments

Single-line comment:

```python
# This is a comment
```

Inline comment:

```python
age = 25  # user's age
```

Comments are useful for explaining code to humans.

---

# 📥 09. Input & 📤 Output

## 📥 Input

```python
name = input("Enter your name: ")
```

## 📤 Output

```python
print(name)
```

### 🔄 Flow

```text
👤 User
   ↓
📥 input()
   ↓
🏷️ name
   ↓
📤 print()
   ↓
🖥️ Output
```

---

# 🧪 10. First Python Program

This example combines several fundamentals:

```python
# 🐍 My first Python program

name = input("Enter your name: ")
age = int(input("Enter your age: "))

if age >= 18:
    status = "Adult"
else:
    status = "Minor"

print(f"Hello, {name}!")
print(f"You are {status}.")
```

### 🧩 Concepts Used

```text
📝 Comments
🏷️ Names
📦 Objects
📥 Input
🔄 Type Conversion
🔀 Condition
📐 Indentation
🧮 Expression
📤 Output
🔤 Strings
```

---

# 🧠 Master Mental Model

Keep this model in your head while learning Python:

```text
                    🐍 PYTHON
                        │
        ┌───────────────┼────────────────┐
        ▼               ▼                ▼
   📝 Syntax         🧠 Objects       ⚙️ Execution
        │               │                │
        ▼               ▼                ▼
 Statements         Values          Python Runtime
 Expressions        Types
 Indentation        References
                    Names
```

### ⭐ Core Chain

```text
📝 Source Code
      ↓
🧩 Statements + Expressions
      ↓
🧠 Objects
      ↓
🏷️ Names / References
      ↓
⚙️ Execution
      ↓
📤 Result
```

---

# 🎯 Learning Objectives

After completing this folder, you should be able to:

- ✅ Explain what Python is
- ✅ Understand Python's basic execution model
- ✅ Distinguish statements from expressions
- ✅ Understand objects and values
- ✅ Understand names and references
- ✅ Explain dynamic typing
- ✅ Read Python indentation correctly
- ✅ Use basic input and output
- ✅ Recognize literals and identifiers
- ✅ Understand basic operators
- ✅ Identify common error categories
- ✅ Write a small Python program from scratch

---

# 🧪 Practice Checklist

```text
☐ Explain Python in your own words
☐ Draw the name → object relationship
☐ Explain dynamic typing
☐ Identify statements
☐ Identify expressions
☐ Explain indentation
☐ Use input()
☐ Use print()
☐ Write an if/else program
☐ Predict simple expression results
☐ Explain what happens conceptually during execution
```

---

# 🏆 Mastery Standard

You are ready to move forward when you can confidently answer:

> 🧠 **"In Python, what is the difference between a name, an object, a reference, a statement and an expression?"**

And you can explain it with a diagram like:

```text
🏷️ name
   │
   │ reference
   ▼
📦 object
   │
   ├── 🧬 type
   └── 💾 value/state
```

---

## 🚀 Next

➡️ **02_📝_Syntax**

Before moving there, make sure the fundamentals mental model is clear.

---

<div align="center">

### 🐍 Python Language Learning

**Learn → Understand → Practice → Predict → Master**

🔥 **Fundamentals First. Deep Understanding Always.**

</div>
