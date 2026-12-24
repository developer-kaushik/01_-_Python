# 🔀 Python Control Flow

> 🎯 **Goal:** Python program ka execution flow deeply samajhna — **conditions, branching, loops, loop control, `else`, nested flow, `match/case`, truthiness, short-circuiting aur control-flow design** ke saath.

---

## 🗺️ Control Flow Learning Map

| # | 🔀 Concept | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Control Flow kya hai | Program execution direction |
| 02 | 📐 Sequential Flow | Top-to-bottom execution |
| 03 | 🔀 Conditional Flow | Decision making |
| 04 | `if` | Single condition |
| 05 | `elif` | Multiple conditions |
| 06 | `else` | Fallback branch |
| 07 | 🎯 Truthiness | Condition evaluation |
| 08 | 🧠 Nested Conditions | Conditions inside conditions |
| 09 | 🔗 Logical Conditions | `and`, `or`, `not` |
| 10 | ⚡ Short-Circuiting | Lazy condition evaluation |
| 11 | 🔄 `for` Loop | Iteration |
| 12 | 🔢 `range()` | Numeric iteration |
| 13 | 📦 Iterable | Objects used by loops |
| 14 | 🌀 Iterator | `iter()` / `next()` |
| 15 | 🛑 `break` | Exit loop |
| 16 | ⏭️ `continue` | Skip iteration |
| 17 | 📦 Loop `else` | No-break completion |
| 18 | 🔁 Nested Loops | Loop inside loop |
| 19 | 🔄 `while` | Condition-based repetition |
| 20 | 🛑 Infinite Loops | Loop termination |
| 21 | 🎯 `match` | Structural pattern matching |
| 22 | `case` | Pattern branch |
| 23 | `_` Wildcard | Fallback pattern |
| 24 | 🧩 Guards | `case ... if` |
| 25 | ⏭️ `pass` | Placeholder block |
| 26 | 🔙 `return` | Exit function |
| 27 | 🚨 Exceptions | Flow interruption |
| 28 | 🧱 `try/except/finally` | Exception flow |
| 29 | 🧠 Nested Flow Design | Readable branching |
| 30 | 🧪 Flow Tracing | Predict execution |
| 31 | ⚠️ Common Mistakes | Control-flow bugs |
| 32 | 🏆 Control Flow Mastery | Complete mental model |

---

# 🧠 01. Control Flow Kya Hai?

**Control flow** batata hai ki program ke statements kis order mein execute honge.

Normal:

```python
print("A")
print("B")
print("C")
```

Flow:

```text
▶️ Start
  ↓
"A"
  ↓
"B"
  ↓
"C"
  ↓
🏁 End
```

But conditions aur loops execution path change kar dete hain.

```text
                  🔀 CONTROL FLOW
                        │
          ┌─────────────┼─────────────┐
          ▼             ▼             ▼
       📐 Sequence    🔀 Branch     🔄 Loop
          │             │             │
       A → B → C     if/else       for/while
```

---

# 📐 02. Sequential Flow

Python normally code ko top-to-bottom execute karta hai.

```python
first = 10
second = 20

result = first + second

print(result)
```

Flow:

```text
1️⃣ first
 ↓
2️⃣ second
 ↓
3️⃣ result
 ↓
4️⃣ print
```

---

# 🔀 03. Conditional Flow

Decision making:

```text
❓ Condition
   │
 ┌─┴─┐
 ▼   ▼
✅    ❌
│     │
A     B
```

Python ke main conditional constructs:

```text
if
elif
else
match
case
```

---

# `if` 04. Single Condition

```python
age = 25

if age >= 18:
    print("✅ Adult")
```

Flow:

```text
age >= 18?
   │
 ├── ✅ Yes → print
 └── ❌ No  → continue
```

---

# `elif` 05. Multiple Conditions

```python
score = 75

if score >= 90:
    grade = "A"
elif score >= 70:
    grade = "B"
else:
    grade = "C"

print(grade)
```

Flow:

```text
score >= 90?
   │
 ├── ✅ → A
 └── ❌
       ↓
   score >= 70?
       │
    ┌──┴──┐
    ✅    ❌
    B      C
```

---

# `else` 06. Fallback Branch

```python
age = 15

if age >= 18:
    print("✅ Adult")
else:
    print("🧒 Minor")
```

`else` tab execute hota hai jab preceding condition chain select nahi hoti.

---

# 🎯 07. Truthiness

Conditions values ko truthy/falsey evaluate karti hain.

Common falsey:

```text
False
None
0
0.0
0j
""
[]
()
{}
set()
```

Example:

```python
items = []

if items:
    print("📦 Has items")
else:
    print("📭 Empty")
```

---

# 🧠 08. Nested Conditions

Condition ke andar condition:

```python
age = 25
has_id = True

if age >= 18:
    if has_id:
        print("✅ Allowed")
    else:
        print("🪪 ID required")
else:
    print("❌ Underage")
```

Structure:

```text
if age >= 18:
│
├── if has_id
│   ├── ✅ Allowed
│   └── 🪪 ID required
│
└── ❌ Underage
```

---

# 🔗 09. Logical Conditions

Conditions combine karna:

```python
age = 25
has_id = True

if age >= 18 and has_id:
    print("✅ Allowed")
```

OR:

```python
if is_admin or is_owner:
    print("🔐 Access")
```

NOT:

```python
if not is_deleted:
    print("📄 Active")
```

---

# ⚡ 10. Short-Circuiting

`and` / `or` second operand ko condition ke basis par skip kar sakte hain.

```python
False and expensive_check()
```

`expensive_check()` call nahi hoga.

```python
True or expensive_check()
```

Again, right side skip hoga.

Mental model:

```text
AND:
False → 🛑 STOP

OR:
True → 🛑 STOP
```

Useful:

```python
user and user.profile
```

or safer modern alternatives depending on the actual data model.

---

# 🔄 11. `for` Loop

Iterable ke elements par iterate karta hai.

```python
skills = ["Python", "React", "SQL"]

for skill in skills:
    print(skill)
```

Flow:

```text
📦 skills
  ↓
1️⃣ Python
  ↓
2️⃣ React
  ↓
3️⃣ SQL
  ↓
🏁 End
```

---

# 🔢 12. `range()`

Numeric iteration:

```python
for number in range(5):
    print(number)
```

Output:

```text
0
1
2
3
4
```

Forms:

```python
range(stop)
range(start, stop)
range(start, stop, step)
```

Example:

```python
for number in range(2, 10, 2):
    print(number)
```

Output:

```text
2
4
6
8
```

---

# 📦 13. Iterable

`for` loop ko iterable object chahiye.

Examples:

```text
🔤 str
📋 list
📦 tuple
📚 dict
🔢 set
🔢 range
🌀 iterator
```

Example:

```python
for char in "Python":
    print(char)
```

---

# 🌀 14. Iterator

Iterable se iterator obtain kiya ja sakta hai:

```python
numbers = [1, 2, 3]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))
```

Mental model:

```text
📦 Iterable
    ↓
  iter()
    ↓
🌀 Iterator
    ↓
  next()
    ↓
📤 Next value
```

---

# 🛑 15. `break`

Current loop immediately terminate karta hai.

```python
for number in range(10):
    if number == 5:
        break

    print(number)
```

Output:

```text
0
1
2
3
4
```

Flow:

```text
loop
 ↓
number == 5?
 ↓
✅ → 🛑 break
```

---

# ⏭️ 16. `continue`

Current iteration skip karke next iteration par jata hai.

```python
for number in range(5):
    if number == 2:
        continue

    print(number)
```

Output:

```text
0
1
3
4
```

Mental model:

```text
Current iteration
       ↓
   continue
       ↓
⏭️ Next iteration
```

---

# 📦 17. Loop `else`

Python loops ke saath `else` use kar sakta hai.

`for` loop ka `else` tab execute hota hai jab loop normally complete ho — yani `break` se terminate na ho.

```python
for number in range(3):
    print(number)
else:
    print("✅ Loop completed")
```

With `break`:

```python
for number in range(5):
    if number == 2:
        break
else:
    print("✅ Completed without break")
```

Yahan `else` run nahi hota.

### 🔍 Search Pattern

```python
for number in numbers:
    if number == target:
        print("🎯 Found")
        break
else:
    print("❌ Not found")
```

Ye Python ka powerful pattern hai.

---

# 🔁 18. Nested Loops

Loop ke andar loop:

```python
for row in range(3):
    for column in range(3):
        print(row, column)
```

Structure:

```text
🔄 Outer Loop
 ├── 🔄 Inner Loop
 ├── 🔄 Inner Loop
 └── 🔄 Inner Loop
```

Common use:

```text
📊 Matrix
🧩 Grid
🔍 Pair combinations
```

---

# 🔄 19. `while` Loop

Condition true hone tak repeat:

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

Flow:

```text
condition?
   │
 ├── ✅ → body → condition
 └── ❌ → end
```

---

# 🛑 20. Infinite Loop

Agar condition kabhi false na ho:

```python
while True:
    print("🔄 Running")
```

Ye intentional bhi ho sakta hai, especially event loops/services mein, but exit mechanism usually required hota hai.

Example:

```python
while True:
    command = input("Command: ")

    if command == "quit":
        break
```

---

# 🎯 21. `match`

Structural pattern matching:

```python
command = "start"

match command:
    case "start":
        print("🚀 Starting")
    case "stop":
        print("🛑 Stopping")
    case _:
        print("❓ Unknown")
```

Mental model:

```text
🎯 match value
      │
 ┌────┼────┐
 ▼    ▼    ▼
case case case
```

---

# `case` 22. Pattern Branch

Each `case` ek pattern branch hai.

```python
status = 200

match status:
    case 200:
        print("✅ OK")
    case 404:
        print("🔎 Not found")
    case 500:
        print("🚨 Server error")
```

---

# `_` 23. Wildcard Pattern

```python
match command:
    case "start":
        print("🚀 Start")
    case "stop":
        print("🛑 Stop")
    case _:
        print("❓ Other")
```

`_` wildcard/fallback pattern ki tarah use ho sakta hai.

---

# 🧩 24. Guards

Pattern ke saath condition:

```python
score = 85

match score:
    case value if value >= 90:
        print("🏆 A")
    case value if value >= 70:
        print("🥈 B")
    case _:
        print("📚 C")
```

Conceptually:

```text
🎯 Pattern match
      ↓
🛡️ Guard condition
      ↓
📤 Branch
```

---

# ⏭️ 25. `pass`

Jab syntax ke liye block required ho but abhi action nahi:

```python
if feature_enabled:
    pass
```

Function:

```python
def future_feature():
    pass
```

`pass` flow ko special jump nahi deta; basically no-op statement hai.

---

# 🔙 26. `return`

Function execution immediately leave karta hai aur optionally value return karta hai.

```python
def check_age(age):
    if age < 18:
        return "❌ Minor"

    return "✅ Adult"
```

Flow:

```text
⚙️ Function
   ↓
condition
 ├── ✅ → return
 └── ❌ → continue
```

---

# 🚨 27. Exceptions and Control Flow

Exception normal execution flow interrupt kar sakta hai.

```python
try:
    result = 10 / 0
except ZeroDivisionError:
    print("🚨 Cannot divide by zero")
```

Flow:

```text
try
 ↓
⚙️ operation
 ↓
💥 exception
 ↓
except
 ↓
➡️ continue after handler
```

---

# 🧱 28. `try / except / finally`

```python
try:
    print("🔧 Work")
except ValueError:
    print("🚨 Handle error")
finally:
    print("🧹 Cleanup")
```

Conceptual flow:

```text
          try
           │
     ┌─────┴─────┐
     ▼           ▼
  ✅ success    ❌ error
     │           │
     │         except
     │           │
     └─────┬─────┘
           ▼
        finally
```

---

# 🧠 29. Nested Flow Design

Too much nesting:

```python
if user:
    if user.is_active:
        if user.has_permission:
            if user.profile:
                ...
```

Can become hard to read.

Often clearer with early exits:

```python
if user is None:
    return

if not user.is_active:
    return

if not user.has_permission:
    return

if user.profile is None:
    return

# ✅ Main logic
```

Mental model:

```text
❌ Deep nesting
✅ Guard clauses
```

---

# 🧠 30. Guard Clauses

Function:

```python
def process_user(user):
    if user is None:
        return

    if not user.is_active:
        return

    if not user.has_permission:
        return

    print("✅ Processing user")
```

Benefits:

```text
📖 Readability
🧠 Simpler flow
⬇️ Less nesting
```

---

# 🎯 31. Flow Tracing Example

Code:

```python
for number in range(5):
    if number == 1:
        continue

    if number == 3:
        break

    print(number)
else:
    print("Done")
```

Trace:

```text
number = 0
 → print 0

number = 1
 → continue

number = 2
 → print 2

number = 3
 → break

🛑 loop ends
❌ else does not run
```

Output:

```text
0
2
```

---

# 🧪 32. Complete Control Flow Example

```python
users = [
    {"name": "Kaushik", "age": 25, "active": True},
    {"name": "Alex", "age": 16, "active": True},
    {"name": "Sam", "age": 30, "active": False},
]

for user in users:

    if not user["active"]:
        continue

    if user["age"] < 18:
        print(f"🧒 {user['name']} → Minor")
        continue

    print(f"✅ {user['name']} → Adult")
```

Flow:

```text
📋 users
   ↓
🔄 each user
   │
   ├── inactive → ⏭️ continue
   │
   ├── under 18 → 🧒 + continue
   │
   └── adult → ✅ process
```

---

# 🧩 33. Control Flow Categories

```text
                       🔀 CONTROL FLOW
                              │
        ┌─────────────────────┼─────────────────────┐
        ▼                     ▼                     ▼
      📐 Sequence          🔀 Selection          🔄 Iteration
        │                     │                     │
      top → bottom       if / elif / else       for / while
                              │                     │
                              ▼                     ▼
                         🎯 match/case        break/continue
```

Additional flow exits:

```text
🔙 return
🚨 raise
⏭️ pass
```

---

# ⚠️ 34. Common Mistakes

## ❌ Forgetting indentation

```python
if age >= 18:
print("Adult")
```

Correct:

```python
if age >= 18:
    print("Adult")
```

---

## ❌ Infinite `while`

```python
count = 0

while count < 5:
    print(count)
```

`count` update nahi hua.

Correct:

```python
count = 0

while count < 5:
    print(count)
    count += 1
```

---

## ❌ `break` vs `continue`

```text
🛑 break
→ complete loop stop

⏭️ continue
→ current iteration skip
```

---

## ❌ Assuming loop `else` means "condition false"

Loop `else` specifically normal loop completion without `break` se related hai.

---

## ❌ Overusing nested conditions

Many nesting levels readability hurt kar sakte hain.

Prefer guard clauses where appropriate.

---

## ❌ Wrong `match` fallback

```python
match command:
    case _:
        ...
    case "start":
        ...
```

Wildcard first hone par later cases unreachable/invalid design ho sakte hain.

Put fallback last.

---

# 🧪 35. Prediction Practice

### Challenge 1

```python
x = 10

if x > 5:
    print("A")
else:
    print("B")
```

### Challenge 2

```python
for i in range(5):
    if i == 2:
        continue
    print(i)
```

### Challenge 3

```python
for i in range(5):
    if i == 2:
        break
    print(i)
else:
    print("Done")
```

### Challenge 4

```python
count = 0

while count < 3:
    print(count)
    count += 1
```

### Challenge 5

```python
value = ""

if value:
    print("A")
else:
    print("B")
```

---

# 🧪 36. Complete Control Flow Practice

```python
users = [
    {"name": "Kaushik", "age": 25, "active": True},
    {"name": "Alex", "age": 16, "active": True},
    {"name": "Sam", "age": 30, "active": False},
]

for user in users:

    # ⏭️ Skip inactive users
    if not user["active"]:
        continue

    # 🔀 Age decision
    if user["age"] >= 18:
        status = "Adult"
    else:
        status = "Minor"

    print(f"👤 {user['name']} → {status}")


# 🎯 Match
command = "start"

match command:
    case "start":
        print("🚀 Start")
    case "stop":
        print("🛑 Stop")
    case _:
        print("❓ Unknown")


# 🔄 While
count = 3

while count > 0:
    print(f"⏳ {count}")
    count -= 1

print("🚀 Go!")
```

---

# 🧠 37. Control Flow Master Mental Model

```text
                       🧠 PROGRAM
                           │
                           ▼
                    📐 SEQUENTIAL FLOW
                           │
              ┌────────────┼────────────┐
              ▼            ▼            ▼
           🔀 Branch      🔄 Loop      🚨 Exception
              │            │            │
          if/elif/else   for/while   try/except
              │            │            │
          match/case   break/continue  finally
              │
              ▼
         📤 Execution Path
```

---

# 🎯 38. Flow Decision Model

```text
❓ Is a decision needed?
        │
       YES
        ↓
   🔀 if / match

❓ Is repetition needed?
        │
       YES
        ↓
   🔄 for / while

❓ Stop loop early?
        │
       YES
        ↓
      🛑 break

❓ Skip current iteration?
        │
       YES
        ↓
     ⏭️ continue

❓ Leave function?
        │
       YES
        ↓
     🔙 return

❓ Exceptional situation?
        │
       YES
        ↓
     🚨 raise
```

---

# 🏆 39. Control Flow Checklist

```text
☐ Explain control flow
☐ Understand sequential execution
☐ Use if
☐ Use elif
☐ Use else
☐ Understand truthiness
☐ Build nested conditions
☐ Combine conditions with and/or/not
☐ Understand short-circuiting
☐ Use for
☐ Use range()
☐ Understand iterables
☐ Understand iterators
☐ Use break
☐ Use continue
☐ Understand loop else
☐ Build nested loops
☐ Use while
☐ Prevent accidental infinite loops
☐ Use match
☐ Use case
☐ Use wildcard _
☐ Use guards
☐ Understand pass
☐ Use return for function flow
☐ Understand exception flow
☐ Understand try/except/finally
☐ Use guard clauses
☐ Trace execution manually
☐ Design readable control flow
```

---

# 🏆 40. Mastery Standard

Tumhe ye code mentally trace karna aana chahiye:

```python
for number in range(1, 10):

    if number % 2 == 0:
        continue

    if number > 7:
        break

    print(number)
else:
    print("Completed")
```

Expected reasoning:

```text
1 → print
2 → continue
3 → print
4 → continue
5 → print
6 → continue
7 → print
8 → break
```

Therefore:

```text
📤 1
📤 3
📤 5
📤 7
🛑 break
❌ loop else does not execute
```

---

# 🔥 Golden Rules

```text
1️⃣ 📐 Python normally executes top-to-bottom.

2️⃣ 🔀 if/elif/else execution path change karte hain.

3️⃣ 🎯 Conditions truthiness use karti hain.

4️⃣ 🔄 for iterable par iterate karta hai.

5️⃣ 🔁 while condition true rehne tak repeat karta hai.

6️⃣ 🛑 break complete loop terminate karta hai.

7️⃣ ⏭️ continue current iteration skip karta hai.

8️⃣ 📦 Loop else normal completion without break par execute ho sakta hai.

9️⃣ 🎯 match/case structural patterns ke liye hai.

🔟 🔙 return function execution leave karta hai.

1️⃣1️⃣ 🚨 Exception normal flow interrupt kar sakta hai.

1️⃣2️⃣ 🧠 Guard clauses excessive nesting ko reduce kar sakte hain.

1️⃣3️⃣ 📖 Readable control flow > clever control flow.
```

---

# 🚀 Next

➡️ **10_⚙️_Functions**

<div align="center">

### 🐍 Python Language Learning

**Control Flow → Functions → Scope → Collections → OOP → Deep Python**

🔥 **Don't just write branches and loops. Design a clear execution path.**

</div>
