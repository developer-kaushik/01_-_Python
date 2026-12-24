# ➕ Python Operators

> 🎯 **Goal:** Python operators ko deeply understand karna — arithmetic, comparison, logical, bitwise, assignment, membership, identity, precedence, associativity, short-circuiting aur real-world usage.

## 🗺️ Operators Learning Map

| # | ➕ Topic | 🎯 Focus |
|---:|---|---|
| 01 | 🧠 Operator | Operator vs operand |
| 02 | 🔢 Arithmetic | `+ - * / // % **` |
| 03 | 🔍 Comparison | `== != < > <= >=` |
| 04 | 🔗 Chained Comparison | `a < b < c` |
| 05 | 🧠 Logical | `and or not` |
| 06 | 🆔 Identity | `is`, `is not` |
| 07 | 🔎 Membership | `in`, `not in` |
| 08 | 💾 Bitwise | `& \| ^ ~ << >>` |
| 09 | 📦 Assignment | `=` |
| 10 | 🔄 Augmented Assignment | `+=`, `-=`, etc. |
| 11 | 🧠 Walrus | `:=` |
| 12 | 🔀 Conditional Expression | `A if condition else B` |
| 13 | 🧵 String Operations | Concatenation / repetition |
| 14 | 📋 Sequence Operations | Lists / tuples |
| 15 | 🧠 Operator Overloading | Special methods |
| 16 | 📊 Precedence | Evaluation order |
| 17 | 🔗 Associativity | Grouping |
| 18 | ⚡ Short-Circuiting | Lazy `and` / `or` |
| 19 | 🎯 Truthiness | Truthy / falsey |
| 20 | ⚠️ Common Mistakes | Operator pitfalls |
| 21 | 🧪 Prediction | Output tracing |
| 22 | 🏆 Mastery | Complete mental model |

---

# 🧠 01. Operator Kya Hai?

Operator ek symbol ya keyword hai jo operands ke saath operation express karta hai.

```python
10 + 20
```

```text
10 → operand
+  → operator
20 → operand
```

Mental model:

```text
📦 Operand + 📦 Operand
          ↓
       🧮 Operation
          ↓
       📤 Result
```

---

# 🔢 02. Arithmetic Operators

```text
+   Addition
-   Subtraction
*   Multiplication
/   True Division
//  Floor Division
%   Modulo
**  Exponentiation
```

Example:

```python
a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)
```

Results:

```text
13
7
30
3.333...
3
1
1000
```

---

# `/` 03. Division

```python
10 / 4
```

➡️ `2.5`

`/` regular division karta hai aur Python mein result usually `float` hota hai.

```python
print(type(10 / 2))
```

➡️ `float`

---

# `//` 04. Floor Division

```python
10 // 4
```

➡️ `2`

Negative values:

```python
-10 // 4
```

➡️ `-3`

Why?

```text
10 / 4  = 2.5
floor   = 2

-10 / 4 = -2.5
floor   = -3
```

> 🧠 Floor ka matlab negative infinity ki taraf round karna.

---

# `%` 05. Modulo

Remainder:

```python
10 % 3
```

➡️ `1`

Common use:

```python
number = 10

if number % 2 == 0:
    print("✅ Even")
```

---

# `**` 06. Exponentiation

```python
2 ** 3
```

➡️ `8`

Important:

```python
2 ** 3 ** 2
```

means:

```python
2 ** (3 ** 2)
```

➡️ `512`

Exponentiation right-associative hai.

---

# 🔍 07. Comparison Operators

```text
==   Equal
!=   Not Equal
<    Less than
>    Greater than
<=   Less/equal
>=   Greater/equal
```

Example:

```python
age = 25

print(age == 25)
print(age != 18)
print(age > 18)
print(age >= 18)
print(age < 100)
print(age <= 25)
```

Results normally `True` / `False`.

---

# 🔗 08. Chained Comparisons

Python comparisons chain kar sakta hai:

```python
age = 25

if 18 <= age < 60:
    print("✅ In range")
```

Conceptually:

```text
18 <= age
AND
age < 60
```

---

# 🧠 09. Logical Operators

```text
and
or
not
```

---

# `and` 10. Logical AND

```python
age = 25
has_id = True

if age >= 18 and has_id:
    print("✅ Allowed")
```

Important advanced behavior:

```python
result = "Hello" and "Python"
print(result)
```

➡️ `"Python"`

`and` always literal `True` return nahi karta; it can return an operand.

---

# `or` 11. Logical OR

```python
is_admin = False
is_owner = True

if is_admin or is_owner:
    print("✅ Access granted")
```

Operand-return behavior:

```python
result = "" or "Guest"
print(result)
```

➡️ `"Guest"`

---

# `not` 12. Logical NOT

```python
is_active = False

print(not is_active)
```

➡️ `True`

`not` boolean result produce karta hai.

---

# 🆔 13. Identity Operators

```text
is
is not
```

Identity object sameness compare karta hai.

```python
a = []
b = a

print(a is b)
```

➡️ `True`

---

# 🧠 14. `is` vs `==`

```python
a = [1, 2]
b = [1, 2]

print(a == b)
print(a is b)
```

Possible:

```text
True
False
```

Meaning:

```text
== → equal values?
is → same object?
```

Common singleton check:

```python
value = None

if value is None:
    print("🚫 No value")
```

---

# 🔎 15. Membership Operators

```text
in
not in
```

List:

```python
skills = ["Python", "React"]

print("Python" in skills)
```

➡️ `True`

String:

```python
print("Py" in "Python")
```

➡️ `True`

Dictionary:

```python
user = {
    "name": "Kaushik",
    "age": 25,
}

print("name" in user)
```

For dictionaries, membership checks keys by default.

---

# 💾 16. Bitwise Operators

```text
&   AND
|   OR
^   XOR
~   NOT
<<  Left Shift
>>  Right Shift
```

---

# `&` 17. Bitwise AND

```python
5 & 3
```

Binary:

```text
5 → 101
3 → 011

    101
AND 011
    ---
    001
```

➡️ `1`

---

# `|` 18. Bitwise OR

```python
5 | 3
```

```text
  101
OR 011
  ---
  111
```

➡️ `7`

---

# `^` 19. Bitwise XOR

Different bits → `1`.

```python
5 ^ 3
```

```text
  101
XOR 011
    ---
    110
```

➡️ `6`

---

# `~` 20. Bitwise NOT

```python
~5
```

Python integer behavior:

```text
~x == -(x + 1)
```

So:

```python
~5
```

➡️ `-6`

---

# `<<` 21. Left Shift

```python
5 << 1
```

```text
101 << 1
↓
1010
```

➡️ `10`

---

# `>>` 22. Right Shift

```python
20 >> 2
```

```text
10100 >> 2
↓
00101
```

➡️ `5`

---

# 📦 23. Assignment Operator

```python
x = 10
```

Mental model:

```text
🏷️ x
 ↓
🔗 binding
 ↓
📦 10
```

`=` comparison nahi karta.

---

# 🔄 24. Augmented Assignment

Common forms:

```text
+=
-=
*=
/=
//=
%=
**=
&=
|=
^=
<<=
>>=
```

Example:

```python
count = 10
count += 5

print(count)
```

➡️ `15`

Conceptually similar to:

```python
count = count + 5
```

but for custom objects there can be observable differences because augmented assignment may use in-place protocols when available.

---

# 🧠 25. Walrus Operator `:=`

Assignment expression:

```python
if (length := len("Python")) > 5:
    print(f"📏 Length = {length}")
```

Meaning:

```text
:= 
 ↓
Assign value
 +
Produce expression value
```

Use only where readability remains clear.

---

# 🔀 26. Conditional Expression

Compact conditional:

```python
age = 25

status = "Adult" if age >= 18 else "Minor"
```

Equivalent:

```python
if age >= 18:
    status = "Adult"
else:
    status = "Minor"
```

---

# 🧵 27. String Operators

Concatenation:

```python
full_name = "Kaushik" + " Developer"
```

Repetition:

```python
line = "-" * 20
```

Membership:

```python
"Python" in "Python Language"
```

---

# 📋 28. Sequence Operators

List:

```python
a = [1, 2]
b = [3, 4]

print(a + b)
print(a * 2)
```

Tuple:

```python
x = (1, 2)
y = (3, 4)

print(x + y)
```

---

# 🧠 29. Operator Overloading

Custom classes operator behavior define kar sakti hain using special methods.

```python
class Money:
    def __init__(self, amount):
        self.amount = amount

    def __add__(self, other):
        return Money(self.amount + other.amount)


a = Money(100)
b = Money(50)

c = a + b

print(c.amount)
```

Conceptually:

```text
a + b
 ↓
a.__add__(b)
```

Examples:

```text
+   → __add__
-   → __sub__
*   → __mul__
==  → __eq__
<   → __lt__
len → __len__
```

---

# 📊 30. Operator Precedence

Example:

```python
result = 2 + 3 * 4
```

Multiplication first:

```text
3 * 4 = 12
2 + 12 = 14
```

➡️ `14`

### 🏆 Simplified Order

Higher → lower:

```text
()
**
+x -x ~x
* / // %
+ -
<< >>
&
^
|
comparisons / in / is
not
and
or
if ... else
:=
```

> 💡 Use parentheses when intent needs to be obvious.

---

# 🔗 31. Associativity

Most same-precedence binary operators group left-to-right:

```python
10 - 3 - 2
```

Means:

```python
(10 - 3) - 2
```

➡️ `5`

Exponentiation groups right-to-left:

```python
2 ** 3 ** 2
```

Means:

```python
2 ** (3 ** 2)
```

➡️ `512`

---

# ⚡ 32. Short-Circuiting

`and` / `or` unnecessary right-hand evaluation ko skip kar sakte hain.

```python
False and expensive_operation()
```

Second side evaluate nahi hogi.

```python
True or expensive_operation()
```

Second side evaluate nahi hogi.

Mental model:

```text
and:
False → 🛑 STOP

or:
True → 🛑 STOP
```

---

# 🎯 33. Truthiness

Common falsey objects:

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
    print("Has items")
else:
    print("📭 Empty")
```

---

# 🧩 34. Operator Categories

```text
                       ➕ OPERATORS
                            │
       ┌────────────────────┼────────────────────┐
       ▼                    ▼                    ▼
    🔢 Arithmetic        🔍 Comparison         🧠 Logical
    + - * / // % **      == != < > <= >=      and/or/not
       │
       ├─────────────────────────┐
       ▼                         ▼
    💾 Bitwise                📦 Assignment
    & | ^ ~ << >>             = += -= *= ...
       │
       ┌──────────────────────────────┐
       ▼                              ▼
    🆔 Identity                  🔎 Membership
    is / is not                  in / not in
```

---

# ⚠️ 35. Common Mistakes

## `=` vs `==`

```python
if age = 18:
    ...
```

❌

```python
if age == 18:
    ...
```

✅

## `is` vs `==`

```python
name == "Kaushik"
```

✅ Value equality.

```python
value is None
```

✅ Identity check.

## `/` vs `//`

```python
10 / 4  # 2.5
10 // 4 # 2
```

## Negative floor

```python
-10 // 4  # -3
```

## Logical vs bitwise

```text
and / or / not → 🧠 Logical
& / | / ^ / ~  → 💾 Bitwise
```

## `and` / `or` are not always bool-returning

```python
"Hello" and "Python"
```

➡️ `"Python"`

---

# 🧪 36. Prediction Practice

### Challenge 1

```python
print(2 + 3 * 4)
```

### Challenge 2

```python
print(2 ** 3 ** 2)
```

### Challenge 3

```python
print(10 // 4)
print(-10 // 4)
```

### Challenge 4

```python
print(10 % 3)
```

### Challenge 5

```python
print("A" and "B")
print("" or "Guest")
```

### Challenge 6

```python
a = [1, 2]
b = [1, 2]
c = a

print(a == b)
print(a is b)
print(a is c)
```

### Challenge 7

```python
print(5 & 3)
print(5 | 3)
print(5 ^ 3)
```

### Challenge 8

```python
age = 25

print(18 <= age < 60)
```

---

# 🧪 37. Complete Operator Practice

```python
a = 10
b = 3

# 🔢 Arithmetic
print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)

# 🔍 Comparison
print(a == b)
print(a != b)
print(a > b)
print(a >= b)

# 🧠 Logical
print(a > 5 and b < 5)
print(a < 5 or b < 5)
print(not (a == b))

# 💾 Bitwise
print(a & b)
print(a | b)
print(a ^ b)
print(~a)
print(a << 1)
print(a >> 1)

# 🔎 Membership
skills = ["Python", "React"]
print("Python" in skills)
print("Go" not in skills)

# 🆔 Identity
x = []
y = x
print(x is y)

# 📦 Assignment
count = 10
count += 5
print(count)

# 🔀 Conditional expression
age = 25
status = "Adult" if age >= 18 else "Minor"
print(status)
```

---

# 🏆 38. Operator Master Mental Model

```text
                           ➕ OPERATOR
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
       📦 Operands          🧮 Operation          📤 Result
          │                    │                    │
          ▼                    ▼                    ▼
        values              protocol            value/object
```

Advanced evaluation:

```text
Expression
   ↓
📊 Precedence
   ↓
🔗 Associativity
   ↓
⚡ Short-circuit / evaluation
   ↓
🧠 Operand type / operator protocol
   ↓
📤 Result
```

---

# 🎯 39. Operators Checklist

```text
☐ Operator vs operand
☐ Addition
☐ Subtraction
☐ Multiplication
☐ Division
☐ Floor division
☐ Modulo
☐ Exponentiation
☐ Unary + / -
☐ Equality
☐ Not equal
☐ < > <= >=
☐ Chained comparisons
☐ and
☐ or
☐ not
☐ is / is not
☐ in / not in
☐ Bitwise &, |, ^, ~
☐ << / >>
☐ Assignment
☐ Augmented assignment
☐ Walrus :=
☐ Conditional expression
☐ String operations
☐ Sequence operations
☐ Operator overloading
☐ Precedence
☐ Associativity
☐ Short-circuiting
☐ Truthiness
☐ Output prediction
```

---

# 🔥 Golden Rules

```text
1️⃣ `=` → assignment
2️⃣ `==` → equality
3️⃣ `is` → identity
4️⃣ `/` → true division
5️⃣ `//` → floor division
6️⃣ `%` → remainder
7️⃣ `**` → exponentiation
8️⃣ `and` / `or` → short-circuit + may return operands
9️⃣ `not` → boolean negation
🔟 `in` → membership
1️⃣1️⃣ `& | ^ ~ << >>` → bitwise
1️⃣2️⃣ Parentheses → explicit grouping
1️⃣3️⃣ Operator behavior → operand protocols/types par depend kar sakta hai
```

---

# 🚀 Next

➡️ **09_🔀_Control_Flow**

<div align="center">

### 🐍 Python Language Learning

**Operators → Control Flow → Functions → Collections → OOP → Deep Python**

🔥 **Don't just memorize operators. Understand evaluation order and behavior.**

</div>
