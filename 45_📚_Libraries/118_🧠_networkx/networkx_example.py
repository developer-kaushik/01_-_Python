"""
🐍 Python Networkx — Runnable Learning Lab

Run: python -X utf8 networkx_example.py
Python: 3.11+

Topics:
01. Graph traversal and shortest paths
02. Directed acyclic graph ordering

Unweighted shortest path hop count minimize karta hai. DAG topological order dependencies satisfy karta hai; multiple valid orders possible hain.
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
# 01. GRAPH TRAVERSAL AND SHORTEST PATHS
# ============================================================

def demo_01() -> None:
    section('01 🧪 Graph traversal and shortest paths')
    import networkx as nx
    graph = nx.Graph()
    graph.add_edges_from([("A", "B"), ("B", "C"), ("A", "D"), ("D", "C")])
    print("Nodes:", list(graph.nodes), "Edges:", list(graph.edges))
    print("Shortest path:", nx.shortest_path(graph, "A", "C"))


# ============================================================
# 02. DIRECTED ACYCLIC GRAPH ORDERING
# ============================================================

def demo_02() -> None:
    section('02 🧪 Directed acyclic graph ordering')
    import networkx as nx
    graph = nx.DiGraph([("syntax", "functions"), ("functions", "decorators")])
    print("DAG:", nx.is_directed_acyclic_graph(graph))
    print("Learning order:", list(nx.topological_sort(graph)))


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
        print("Install: python -m pip install networkx")
        raise SystemExit(1) from error
