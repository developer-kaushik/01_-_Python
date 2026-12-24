"""
🔤 Python Strings — Complete All-in-One Learning Lab
==================================================

Run:
    python -X utf8 strings.py

Python: 3.11+ | Dependencies: standard library only

Covers string basics, every public str method (47 on Python 3.13),
Unicode differences, formatting, expected exceptions and practical examples.
Every show() call checks the expected result before printing it.
"""

from __future__ import annotations

import keyword


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 78)
    print(title)
    print("=" * 78)


def show(label: str, actual: object, expected: object) -> None:
    assert actual == expected, f"{label}: expected {expected!r}, got {actual!r}"
    print(f"{label:<48} → {actual!r}")


# ============================================================
# 🧱 STRING BASICS — LITERALS, INDEXING, SLICING, IMMUTABILITY
# ============================================================

def basics_demo() -> None:
    section("🧱 String basics")
    text = "Python"
    show("Single / double quotes", 'Python' == "Python", True)
    show("Length", len(text), 6)
    show("Positive / negative indexing", (text[0], text[-1]), ("P", "n"))
    show("Slice [1:4]", text[1:4], "yth")
    show("Reverse [::-1]", text[::-1], "nohtyP")
    show("Step [::2]", text[::2], "Pto")
    show("Concatenation", "Py" + "thon", "Python")
    show("Repetition", "ha" * 3, "hahaha")
    show("Membership", "yth" in text, True)
    show("Iteration", list("Py"), ["P", "y"])
    show("Escape sequences", "a\nb\tc", "a" + chr(10) + "b" + chr(9) + "c")
    show("Raw string", r"C:\new\text", "C:\\new\\text")
    show("Multiline string", """first
second""", "first\nsecond")
    try:
        text[0] = "J"
    except TypeError as error:
        print("⚠️ Strings are immutable:", type(error).__name__)
    show("Build a changed value", "J" + text[1:], "Jython")
    show("Original remains unchanged", text, "Python")
    show("Empty string truth value", bool(""), False)
    show("Unicode code point", ord("A"), 65)
    show("Code point to text", chr(0x1F40D), "🐍")


# ============================================================
# 🔠 CASE CONVERSION — 01–07
# ============================================================

def case_demo() -> None:
    section("🔠 Case conversion")

    # 01. capitalize() — first character titlecase, remaining characters lowercase.
    show("capitalize()", "pYTHON ROCKS".capitalize(), "Python rocks")
    show("capitalize() on empty text", "".capitalize(), "")

    # 02. casefold() — Unicode-aware caseless matching.
    show("casefold()", "Straße".casefold(), "strasse")
    show("Caseless comparison", "Straße".casefold() == "STRASSE".casefold(), True)

    # 03. lower() — lowercase cased characters.
    show("lower()", "PYTHON 123".lower(), "python 123")
    show("lower() keeps sharp s", "Straße".lower(), "straße")

    # 04. upper() — uppercase cased characters; length can change.
    show("upper()", "Python".upper(), "PYTHON")
    show("upper() can expand characters", "straße".upper(), "STRASSE")

    # 05. swapcase() — reverse case of cased characters.
    show("swapcase()", "PyThOn 123".swapcase(), "pYtHoN 123")
    show("Unicode swapcase is not always reversible", "ß".swapcase().swapcase(), "ss")

    # 06. title() — language-independent word-boundary capitalization.
    show("title()", "hello python world".title(), "Hello Python World")
    show("title() apostrophe pitfall", "they're learning".title(), "They'Re Learning")

    # 07. istitle() — at least one cased character; title-case pattern.
    show("istitle()", "Hello Python".istitle(), True)
    show("istitle() without cased letters", "123".istitle(), False)


# ============================================================
# 🔎 SEARCH AND COUNT — 08–15
# ============================================================

def search_demo() -> None:
    section("🔎 Searching, counting and boundary checks")
    text = "banana"

    # 08. count(sub[, start[, end]]) — count non-overlapping occurrences.
    show("count()", text.count("an"), 2)
    show("count() is non-overlapping", "aaaa".count("aa"), 2)
    show("count() empty substring", "abc".count(""), 4)

    # 09. find(sub[, start[, end]]) — first match index, or -1.
    show("find()", text.find("an"), 1)
    show("find() with bounds", text.find("an", 2, 6), 3)
    show("find() missing", text.find("z"), -1)

    # 10. rfind(sub[, start[, end]]) — last match index, or -1.
    show("rfind()", text.rfind("an"), 3)
    show("rfind() missing", text.rfind("z"), -1)

    # 11. index(sub[, start[, end]]) — find, but raises ValueError if absent.
    show("index()", text.index("an"), 1)
    try:
        text.index("z")
    except ValueError as error:
        print("⚠️ index() missing substring:", type(error).__name__)

    # 12. rindex(sub[, start[, end]]) — last match, or ValueError.
    show("rindex()", text.rindex("an"), 3)
    try:
        text.rindex("z")
    except ValueError as error:
        print("⚠️ rindex() missing substring:", type(error).__name__)

    # 13. startswith(prefix[, start[, end]]) — also accepts a tuple of prefixes.
    show("startswith()", "python.py".startswith("py"), True)
    show("startswith() tuple", "notes.md".startswith(("notes", "readme")), True)
    show("startswith() with start", "hello python".startswith("python", 6), True)

    # 14. endswith(suffix[, start[, end]]) — also accepts a tuple of suffixes.
    show("endswith()", "notes.md".endswith(".md"), True)
    show("endswith() tuple", "photo.png".endswith((".jpg", ".png")), True)

    # 15. replace(old, new[, count]) — count limits replacements.
    show("replace() all", "one one one".replace("one", "two"), "two two two")
    show("replace() limited", "one one one".replace("one", "two", 1), "two one one")
    show("replace() empty old", "ab".replace("", "-"), "-a-b-")


# ============================================================
# ✂️ TRIMMING AND EXACT PREFIX/SUFFIX REMOVAL — 16–20
# ============================================================

def trimming_demo() -> None:
    section("✂️ Whitespace, character sets, prefixes and suffixes")

    # 16. strip([chars]) — remove matching characters from both ends.
    show("strip() whitespace", " \t Python \n".strip(), "Python")
    show("strip() removes a set, not a substring", "abPythonba".strip("ab"), "Python")

    # 17. lstrip([chars]) — remove matching characters from the left.
    show("lstrip()", "  Python  ".lstrip(), "Python  ")
    show("lstrip() character set", "xyxPython".lstrip("xy"), "Python")

    # 18. rstrip([chars]) — remove matching characters from the right.
    show("rstrip()", "  Python  ".rstrip(), "  Python")
    show("rstrip() character set", "Pythonxyx".rstrip("xy"), "Python")

    # 19. removeprefix(prefix) — remove one exact prefix if present.
    show("removeprefix()", "unhappy".removeprefix("un"), "happy")
    show("removeprefix() absent", "happy".removeprefix("un"), "happy")

    # 20. removesuffix(suffix) — remove one exact suffix if present.
    show("removesuffix()", "report.txt".removesuffix(".txt"), "report")
    show("removesuffix() empty suffix", "report".removesuffix(""), "report")


# ============================================================
# 🧩 SPLITTING, PARTITIONING AND JOINING — 21–26
# ============================================================

def splitting_demo() -> None:
    section("🧩 Split, partition and join")

    # 21. split(sep=None, maxsplit=-1) — split from the left.
    show("split() whitespace", "  a   b\tc  ".split(), ["a", "b", "c"])
    show("split() explicit separator", "a,,b,".split(","), ["a", "", "b", ""])
    show("split() maxsplit", "a,b,c".split(",", 1), ["a", "b,c"])
    show("split() empty input with default", "".split(), [])
    show("split() empty input with separator", "".split(","), [""])

    # 22. rsplit(sep=None, maxsplit=-1) — split from the right.
    show("rsplit() maxsplit", "a,b,c".rsplit(",", 1), ["a,b", "c"])
    show("rsplit() whitespace", "a b c".rsplit(None, 1), ["a b", "c"])

    # 23. splitlines(keepends=False) — recognize multiple line boundaries.
    show("splitlines()", "a\nb\r\nc\r".splitlines(), ["a", "b", "c"])
    show("splitlines() keepends", "a\nb\n".splitlines(True), ["a\n", "b\n"])
    show("splitlines() trailing newline", "a\n".splitlines(), ["a"])

    # 24. partition(sep) — always a three-item tuple, at first separator.
    show("partition()", "name=Python=lab".partition("="), ("name", "=", "Python=lab"))
    show("partition() missing", "Python".partition("="), ("Python", "", ""))

    # 25. rpartition(sep) — partition at the last separator.
    show("rpartition()", "a/b/c".rpartition("/"), ("a/b", "/", "c"))
    show("rpartition() missing", "Python".rpartition("="), ("", "", "Python"))

    # 26. join(iterable) — separator joins strings from any iterable.
    show("join()", "-".join(["Python", "string", "methods"]), "Python-string-methods")
    show("join() generator", ",".join(str(number) for number in range(3)), "0,1,2")
    show("join() empty iterable", ",".join([]), "")
    try:
        ",".join(["score", 95])
    except TypeError as error:
        print("⚠️ join() requires strings:", type(error).__name__)
    try:
        "abc".split("")
    except ValueError as error:
        print("⚠️ Empty separator is invalid:", type(error).__name__)


# ============================================================
# 📏 ALIGNMENT, PADDING AND TABS — 27–31
# ============================================================

def alignment_demo() -> None:
    section("📏 Alignment, padding and tab stops")

    # 27. center(width[, fillchar]) — pad both sides to a minimum width.
    show("center()", "Py".center(6, "-"), "--Py--")
    show("center() does not truncate", "Python".center(2), "Python")

    # 28. ljust(width[, fillchar]) — left-align, pad the right side.
    show("ljust()", "Py".ljust(5, "."), "Py...")

    # 29. rjust(width[, fillchar]) — right-align, pad the left side.
    show("rjust()", "Py".rjust(5, "."), "...Py")

    # 30. zfill(width) — zero-pad after an optional leading sign.
    show("zfill()", "42".zfill(5), "00042")
    show("zfill() signed number", "-42".zfill(5), "-0042")
    show("zfill() positive sign", "+42".zfill(5), "+0042")

    # 31. expandtabs(tabsize=8) — advance to the next tab stop.
    show("expandtabs()", "a\tb".expandtabs(4), "a   b")
    show("expandtabs() depends on column", "abcd\tx".expandtabs(4), "abcd    x")
    show("expandtabs() zero tabsize", "a\tb".expandtabs(0), "ab")


# ============================================================
# 🧾 FORMATTING, ENCODING AND TRANSLATION — 32–36
# ============================================================

def formatting_demo() -> None:
    section("🧾 Formatting, UTF-8 and translation tables")

    # 32. format(*args, **kwargs) — positional and named replacement fields.
    show("format() fields", "Hello {}, score={score}".format("Asha", score=95), "Hello Asha, score=95")
    show("format() numeric specification", "{:.2f}".format(3.14159), "3.14")
    show("format() alignment", "{:>6}".format("Py"), "    Py")
    show("format() escaped braces", "{{{}}}".format("Python"), "{Python}")

    # 33. format_map(mapping) — fill named fields directly from a mapping.
    show("format_map()", "{name}: {score}".format_map({"name": "Asha", "score": 95}), "Asha: 95")
    try:
        "{missing}".format_map({})
    except KeyError as error:
        print("⚠️ Missing format key:", type(error).__name__)

    # 34. encode(encoding='utf-8', errors='strict') — text to bytes.
    encoded = "café".encode("utf-8")
    show("encode() UTF-8", encoded, b"caf\xc3\xa9")
    show("bytes.decode() round trip", encoded.decode("utf-8"), "café")
    show("encode() replace errors", "café".encode("ascii", errors="replace"), b"caf?")
    try:
        "café".encode("ascii")
    except UnicodeEncodeError as error:
        print("⚠️ Strict encoding failure:", type(error).__name__)

    # 35. maketrans() — static method builds an ordinal translation mapping.
    table = str.maketrans("ae", "43", "!")
    show("maketrans() two alphabets + deletions", table, {97: 52, 101: 51, 33: None})
    mapping = str.maketrans({"a": "alpha", "!": None})
    show("maketrans() mapping", mapping, {97: "alpha", 33: None})

    # 36. translate(table) — map code points to strings, ordinals or None.
    show("translate() substitute/delete", "a neat!".translate(table), "4 n34t")
    show("translate() expand/delete", "a!".translate(mapping), "alpha")

    # Other formatting syntax is useful but is not a public str method.
    name, score = "Asha", 95
    show("f-string", f"{name}: {score:03d}", "Asha: 095")
    show("Percent formatting", "%s: %d" % (name, score), "Asha: 95")


# ============================================================
# ✅ CHARACTER AND CONTENT CHECKS — 37–47
# ============================================================

def validation_demo() -> None:
    section("✅ Unicode-aware character checks")

    # 37. isalnum() — nonempty, every character alphabetic or numeric.
    show("isalnum()", "Python123".isalnum(), True)
    show("isalnum() underscore", "Python_123".isalnum(), False)

    # 38. isalpha() — nonempty, Unicode letter categories only.
    show("isalpha() Unicode letters", "café".isalpha(), True)
    show("isalpha() contains space", "hello world".isalpha(), False)

    # 39. isascii() — every character ASCII; empty string also qualifies.
    show("isascii()", "Python\n".isascii(), True)
    show("isascii() Unicode text", "café".isascii(), False)
    show("isascii() empty", "".isascii(), True)

    # 40. isdecimal() — nonempty, Unicode decimal digits (Nd).
    show("isdecimal() non-ASCII decimals", "१२३".isdecimal(), True)
    show("isdecimal() superscript", "²".isdecimal(), False)

    # 41. isdigit() — decimal digits plus other digit characters.
    show("isdigit() superscript", "²".isdigit(), True)
    show("isdigit() signed number", "-123".isdigit(), False)

    # 42. isnumeric() — includes fractions and other numeric characters.
    show("isnumeric() fraction", "½".isnumeric(), True)
    show("isdigit() fraction comparison", "½".isdigit(), False)
    show("isnumeric() decimal-point text", "3.14".isnumeric(), False)

    # 43. isidentifier() — identifier syntax; keyword status is separate.
    show("isidentifier()", "user_name2".isidentifier(), True)
    show("isidentifier() starts with digit", "2users".isidentifier(), False)
    show("isidentifier() keyword syntax", "class".isidentifier(), True)
    show("keyword.iskeyword()", keyword.iskeyword("class"), True)

    # 44. islower() — at least one cased character, all cased chars lowercase.
    show("islower()", "python 123!".islower(), True)
    show("islower() digits alone", "123".islower(), False)

    # 45. isupper() — at least one cased character, all cased chars uppercase.
    show("isupper()", "PYTHON 123!".isupper(), True)
    show("isupper() mixed case", "Python".isupper(), False)

    # 46. isspace() — nonempty, every character is Unicode whitespace.
    show("isspace()", " \t\n".isspace(), True)
    show("isspace() empty", "".isspace(), False)

    # 47. isprintable() — printable characters only; empty string qualifies.
    show("isprintable()", "Python 🐍".isprintable(), True)
    show("isprintable() newline", "Python\n".isprintable(), False)
    show("isprintable() empty", "".isprintable(), True)

    # Important distinctions: these predicates are not numeric parsers.
    try:
        int("²")
    except ValueError as error:
        print("⚠️ isdigit() does not guarantee int() accepts text:", type(error).__name__)


# ============================================================
# 🛠️ PRACTICAL EXAMPLES AND COMMON MISTAKES
# ============================================================

def practical_demo() -> None:
    section("🛠️ Practical string workflows")

    raw_name = "  Kaushik   Kumar\t "
    show("Normalize internal whitespace", " ".join(raw_name.split()), "Kaushik Kumar")

    raw_tags = " python, OOP, , strings "
    tags = [part.strip().casefold() for part in raw_tags.split(",") if part.strip()]
    show("Clean comma-separated tags", tags, ["python", "oop", "strings"])

    key, separator, value = "language=Python=3".partition("=")
    show("Parse key-value once", (key, separator, value), ("language", "=", "Python=3"))

    # find() may return zero, so truth-value checks alone are incorrect.
    show("Substring at position zero", "Python".find("Py"), 0)
    show("Use membership for existence", "Py" in "Python", True)

    # strip() treats its argument as a character set, not an exact suffix.
    show("rstrip('.txt') pitfall", "text.txt".rstrip(".txt"), "te")
    show("Exact suffix removal", "text.txt".removesuffix(".txt"), "text")

    # Unicode code-point count differs from encoded bytes and visible glyphs.
    show("UTF-8 bytes versus code points", (len("🐍"), len("🐍".encode("utf-8"))), (1, 4))
    show("Decomposed accent code points", len("e\u0301"), 2)


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    basics_demo()
    case_demo()
    search_demo()
    trimming_demo()
    splitting_demo()
    alignment_demo()
    formatting_demo()
    validation_demo()
    practical_demo()
    print("\n✅ All string examples passed their expected-output checks.")


if __name__ == "__main__":
    main()
