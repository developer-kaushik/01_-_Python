# 🔤 Python Strings — Complete Learning Lab

> 🎯 **Goal:** String basics aur Python ke saare **47 public `str` methods** ko runnable examples, expected outputs aur practical exercises ke saath samajhna.

Existing emoji headings aur numbered examples wala style follow kiya gaya hai. [strings.py](strings.py) mein har `show()` result ko expected value se verify karta hai.

## ▶️ Setup and Run

Python **3.11+** use karo. Third-party packages ki zaroorat nahi hai. Is folder mein terminal open karo:

```powershell
python -X utf8 strings.py
```

Successful run ke end mein `All string examples passed their expected-output checks.` print hoga. Normal run use karo; `python -O` assertions disable karta hai.

## 🧱 String Basics

Code mein ye foundational concepts bhi cover hain:

- Single/double quotes, multiline literals, raw strings aur escape sequences.
- Positive/negative indexing, slicing, step aur reversal.
- Concatenation, repetition, membership, iteration aur `len()`.
- Immutability: existing characters assign nahi kar sakte; changed value construct karo.
- Empty-string truthiness, `ord()`, `chr()` aur Unicode code points.
- f-strings aur `%` formatting, jo `str` methods se separate syntax hain.

## 🗺️ All 47 String Methods

`[...]` optional arguments indicate karta hai. Table teaching shorthand use karti hai; exact positional/keyword restrictions ke liye official signatures dekho. Code mein examples positional arguments use karte hain jahan version compatibility relevant hai.

### 🔠 Case Conversion

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 01 | `capitalize()` | First character titlecase, baaki lowercase | `'pYTHON'.capitalize()` → `'Python'` |
| 02 | `casefold()` | Unicode-aware caseless comparison | `'Straße'.casefold()` → `'strasse'` |
| 03 | `lower()` | Lowercase conversion | `'PYTHON'.lower()` → `'python'` |
| 04 | `upper()` | Uppercase conversion | `'straße'.upper()` → `'STRASSE'` |
| 05 | `swapcase()` | Upper/lower case swap | `'Py'.swapcase()` → `'pY'` |
| 06 | `title()` | Word-based title casing | `'hello python'.title()` → `'Hello Python'` |
| 07 | `istitle()` | Title-case pattern check | `'Hello Python'.istitle()` → `True` |

### 🔎 Search, Count and Replacement

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 08 | `count(sub[, start[, end]])` | Non-overlapping occurrences count | `'banana'.count('an')` → `2` |
| 09 | `find(sub[, start[, end]])` | First index, missing par `-1` | `'banana'.find('an')` → `1` |
| 10 | `rfind(sub[, start[, end]])` | Last index, missing par `-1` | `'banana'.rfind('an')` → `3` |
| 11 | `index(sub[, start[, end]])` | First index, missing par `ValueError` | `'banana'.index('an')` → `1` |
| 12 | `rindex(sub[, start[, end]])` | Last index, missing par `ValueError` | `'banana'.rindex('an')` → `3` |
| 13 | `startswith(prefix[, start[, end]])` | Prefix ya prefix tuple check | `'python.py'.startswith('py')` → `True` |
| 14 | `endswith(suffix[, start[, end]])` | Suffix ya suffix tuple check | `'notes.md'.endswith('.md')` → `True` |
| 15 | `replace(old, new[, count])` | All ya limited replacements | `'one one'.replace('one', 'two', 1)` → `'two one'` |

Search bounds original string ke indices use karte hain; end exclusive hota hai. Sirf existence check ke liye `substring in text` clearer hai. `find()` zero return kar sakta hai, isliye `if text.find(...)` correct existence check nahi hai.

### ✂️ Trimming and Exact Removal

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 16 | `strip([chars])` | Both ends se whitespace ya character set remove | `'  Py  '.strip()` → `'Py'` |
| 17 | `lstrip([chars])` | Left end trim | `'  Py  '.lstrip()` → `'Py  '` |
| 18 | `rstrip([chars])` | Right end trim | `'  Py  '.rstrip()` → `'  Py'` |
| 19 | `removeprefix(prefix)` | One exact prefix remove | `'unhappy'.removeprefix('un')` → `'happy'` |
| 20 | `removesuffix(suffix)` | One exact suffix remove | `'report.txt'.removesuffix('.txt')` → `'report'` |

`strip`, `lstrip`, `rstrip` ka `chars` argument **character set** hai, substring nahi. `'text.txt'.rstrip('.txt')` → `'te'`, jabki `.removesuffix('.txt')` → `'text'`. Exact removal methods Python 3.9+ mein available hain.

### 🧩 Splitting, Partitioning and Joining

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 21 | `split(sep=None, maxsplit=-1)` | Left se split | `'a,b,c'.split(',', 1)` → `['a', 'b,c']` |
| 22 | `rsplit(sep=None, maxsplit=-1)` | Right se split | `'a,b,c'.rsplit(',', 1)` → `['a,b', 'c']` |
| 23 | `splitlines(keepends=False)` | Line boundaries par split | `'a\nb\n'.splitlines()` → `['a', 'b']` |
| 24 | `partition(sep)` | First separator par three-part tuple | `'a=b=c'.partition('=')` → `('a', '=', 'b=c')` |
| 25 | `rpartition(sep)` | Last separator par three-part tuple | `'a=b=c'.rpartition('=')` → `('a=b', '=', 'c')` |
| 26 | `join(iterable)` | String items ko separator se join | `'-'.join(['a', 'b'])` → `'a-b'` |

- Default whitespace splitting consecutive whitespace collapse karta hai; explicit separators empty fields preserve karte hain.
- `''.split()` → `[]`, lekin `''.split(',')` → `['']`.
- Missing separator: `partition()` → `(original, '', '')`; `rpartition()` → `('', '', original)`.
- Empty separator `split()`/`partition()` mein invalid hai.
- `join()` numeric values automatically convert nahi karta; `str(value)` explicitly use karo.
- Real CSV quoting/escaping ke liye `csv` module use karo; comma par simple split complete CSV parser nahi hai.

### 📏 Alignment, Padding and Tabs

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 27 | `center(width[, fillchar])` | Both sides padding | `'Py'.center(6, '-')` → `'--Py--'` |
| 28 | `ljust(width[, fillchar])` | Left-align, right pad | `'Py'.ljust(5, '.')` → `'Py...'` |
| 29 | `rjust(width[, fillchar])` | Right-align, left pad | `'Py'.rjust(5, '.')` → `'...Py'` |
| 30 | `zfill(width)` | Sign ke baad zero padding | `'-42'.zfill(5)` → `'-0042'` |
| 31 | `expandtabs(tabsize=8)` | Next tab stop tak spaces | `'a\tb'.expandtabs(4)` → `'a   b'` |

Padding methods minimum width provide karte hain; longer strings truncate nahi hoti. Fill character exactly one character hona chahiye. Tab expansion current column par depend karta hai; har tab ko fixed count spaces se replace karna equivalent nahi hai. Code-point width terminal display width se differ kar sakti hai.

### 🧾 Formatting, Encoding and Translation

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 32 | `format(*args, **kwargs)` | Replacement fields fill | `'{:.2f}'.format(3.14159)` → `'3.14'` |
| 33 | `format_map(mapping)` | Mapping se named fields fill | `'{name}'.format_map({'name': 'Asha'})` → `'Asha'` |
| 34 | `encode(encoding='utf-8', errors='strict')` | Text se bytes | `'café'.encode('utf-8')` → `b'caf\xc3\xa9'` |
| 35 | `str.maketrans(...)` | Translation mapping create | `str.maketrans('a', '4')` → `{97: 52}` |
| 36 | `translate(table)` | Map, expand ya delete code points | `'a!'.translate(str.maketrans({'a': 'alpha', '!': None}))` → `'alpha'` |

`maketrans()` ke forms:

1. Mapping: character/ordinal keys → string, ordinal ya `None` values.
2. Two equal-length strings: source characters → replacement characters.
3. Two equal-length strings plus deletion string: third argument ke characters → `None`.

`encode()` bytes return karta hai; decoding `bytes.decode()` method hai, `str` method nahi. Default strict encoding unrepresentable characters par exception raise karti hai. `format()` mein literal braces ke liye `{{` aur `}}` use karo.

### ✅ Character and Content Checks

| # | Method | Kaam | Example → output |
|---:|---|---|---|
| 37 | `isalnum()` | Nonempty letters/numeric characters | `'Python123'.isalnum()` → `True` |
| 38 | `isalpha()` | Nonempty Unicode letters | `'café'.isalpha()` → `True` |
| 39 | `isascii()` | All code points ASCII | `''.isascii()` → `True` |
| 40 | `isdecimal()` | Nonempty Unicode decimal digits | `'१२३'.isdecimal()` → `True` |
| 41 | `isdigit()` | Decimal/digit characters | `'²'.isdigit()` → `True` |
| 42 | `isnumeric()` | Broader Unicode numeric characters | `'½'.isnumeric()` → `True` |
| 43 | `isidentifier()` | Python identifier syntax | `'user_name2'.isidentifier()` → `True` |
| 44 | `islower()` | At least one cased character, all lowercase | `'python 123'.islower()` → `True` |
| 45 | `isupper()` | At least one cased character, all uppercase | `'PYTHON 123'.isupper()` → `True` |
| 46 | `isspace()` | Nonempty Unicode whitespace | `' \t\n'.isspace()` → `True` |
| 47 | `isprintable()` | Printable characters only | `'Python\n'.isprintable()` → `False` |

`isdecimal` ⊆ `isdigit` ⊆ `isnumeric` character categories hain. Inhe arbitrary number parsers mat samjho: `'-123'`, `'3.14'` aur `'1e3'` numeric-looking text hain lekin in checks ko pass nahi karte. `'²'.isdigit()` true hai, phir bhi `int('²')` fail hota hai.

`'class'.isidentifier()` true hai, lekin reserved keyword hone ke kaaran normal variable name ke roop mein valid nahi. `keyword.iskeyword()` separately check karo. Empty string ke liye `isascii()` aur `isprintable()` true hain; baaki listed `is...` checks false hain.

## ⚠️ Common Mistakes

- `str` immutable hai; method ka returned value assign karo jab transformed text retain karna ho.
- `title()` human names/contractions ko linguistically correct format karne ki guarantee nahi deta.
- Unicode case conversion length change kar sakti hai; double `swapcase()` original restore karna guaranteed nahi.
- `len()` code points count karta hai; encoded bytes ya visible grapheme count nahi.
- `lower()` aur `casefold()` equivalent nahi; canonical Unicode normalization bhi separate operation hai.
- Format templates code execute nahi karti, lekin untrusted templates ko sensitive objects ke saath render mat karo.

## 🛠️ Practical Workflows

`practical_demo()` mein whitespace cleanup, comma-separated tag normalization, key-value parsing, substring-existence checks, exact extension removal aur UTF-8 length differences ke examples hain.

## 🏋️ Practice

1. User-entered name mein leading/trailing aur repeated internal whitespace clean karo.
2. `casefold()` use karke case-insensitive tag deduplication banao.
3. Filename ka exact `.txt` suffix remove karo; missing suffix ko preserve karo.
4. First `=` par settings line split karo aur missing separator handle karo.
5. Signed account number ko `zfill()` se fixed minimum width do.
6. `isdecimal()`, `isdigit()` aur `isnumeric()` ko ASCII digits, Devanagari digits, superscripts aur fractions par compare karo.
7. `maketrans()` se punctuation delete karke vowels replace karo.
8. Cleaned words ko generator expression aur `join()` se sentence mein combine karo.

## 📚 References and Related Topics

- [Official Python string methods](https://docs.python.org/3.13/library/stdtypes.html#string-methods)
- [String formatting specification](https://docs.python.org/3.13/library/string.html#format-string-syntax)
- [Unicode chapter](../35_%F0%9F%8C%8D_Unicode/README.md)
- [Regular expressions](../33_%F0%9F%94%A4_Regular_Expressions/README.md)
- [`string` standard-library module](../45_%F0%9F%93%9A_Libraries/50_%F0%9F%94%A4_string/README.md)

`str` built-in text type hai; `string` module constants aur `Template` jaise helpers provide karta hai. Is chapter ka scope saare public `str` methods hai; dunder protocol methods separate Dunder Methods chapter mein hain. Method coverage local Python 3.13 ke `dir(str)` ke against verify ki gayi hai.
