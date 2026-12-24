"""
🐍 Python Lxml — Runnable Learning Lab

Run: python -X utf8 lxml_example.py
Python: 3.11+

Topics:
01. Parse XML and query XPath
02. Build and serialize XML

Explicit parser external entities aur network resolution disable karta hai. XPath XML tree queries express karta hai.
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
# 01. PARSE XML AND QUERY XPATH
# ============================================================

def demo_01() -> None:
    section('01 🧪 Parse XML and query XPath')
    from lxml import etree
    parser = etree.XMLParser(resolve_entities=False, no_network=True)
    root = etree.fromstring(b'<courses><course level="basic">Python</course><course level="advanced">OOP</course></courses>', parser)
    print(root.xpath("//course/text()"))
    print(root.xpath('//course[@level="advanced"]/text()'))


# ============================================================
# 02. BUILD AND SERIALIZE XML
# ============================================================

def demo_02() -> None:
    section('02 🧪 Build and serialize XML')
    from lxml import etree
    root = etree.Element("student", name="Asha")
    etree.SubElement(root, "score").text = "95"
    print(etree.tostring(root, encoding="unicode", pretty_print=True))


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
        print("Install: python -m pip install lxml")
        raise SystemExit(1) from error
