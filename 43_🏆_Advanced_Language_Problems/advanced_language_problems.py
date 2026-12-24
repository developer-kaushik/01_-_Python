"""
🐍 Python Advanced Language Problems — Runnable Learning Lab

Run: python -X utf8 advanced_language_problems.py
Python: 3.11+

Topics:
01. Least recently used cache
02. Breadth first shortest path
03. Dynamic programming coin change

LRU OrderedDict operations average O(1) hain; BFS unweighted graphs par shortest path find karta hai. Coin change time O(amount × coin count), space O(amount).
"""

from __future__ import annotations

from collections import OrderedDict, deque
from functools import lru_cache


# ============================================================
# 🧰 HELPERS
# ============================================================

def section(title: str) -> None:
    print("\n" + "=" * 72)
    print(title)
    print("=" * 72)


# ============================================================
# 01. LEAST RECENTLY USED CACHE
# ============================================================

def demo_01() -> None:
    section('01 🧪 Least recently used cache')
    class LRUCache:
        def __init__(self, capacity: int):
            if capacity < 1:
                raise ValueError("capacity must be positive")
            self.capacity = capacity
            self.data: OrderedDict[str, int] = OrderedDict()

        def get(self, key: str) -> int:
            value = self.data[key]
            self.data.move_to_end(key)
            return value

        def put(self, key: str, value: int) -> None:
            self.data[key] = value
            self.data.move_to_end(key)
            if len(self.data) > self.capacity:
                self.data.popitem(last=False)

    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")
    cache.put("c", 3)
    print(list(cache.data.items()))
    assert list(cache.data) == ["a", "c"]


# ============================================================
# 02. BREADTH FIRST SHORTEST PATH
# ============================================================

def demo_02() -> None:
    section('02 🧪 Breadth first shortest path')
    def shortest_path(graph: dict[str, list[str]], start: str, end: str):
        queue = deque([(start, [start])])
        visited = {start}
        while queue:
            node, path = queue.popleft()
            if node == end:
                return path
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, path + [neighbor]))
        return None

    graph = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
    print(shortest_path(graph, "a", "d"))
    assert shortest_path(graph, "d", "a") is None


# ============================================================
# 03. DYNAMIC PROGRAMMING COIN CHANGE
# ============================================================

def demo_03() -> None:
    section('03 🧪 Dynamic programming coin change')
    def minimum_coins(coins: tuple[int, ...], amount: int) -> int:
        if amount < 0 or any(coin <= 0 for coin in coins):
            raise ValueError("amount must be nonnegative and coins positive")
        best = [0] + [amount + 1] * amount
        for value in range(1, amount + 1):
            best[value] = min((best[value - coin] + 1 for coin in coins if coin <= value), default=amount + 1)
        return -1 if best[amount] > amount else best[amount]

    print(minimum_coins((1, 3, 4), 6))
    assert minimum_coins((1, 3, 4), 6) == 2
    assert minimum_coins((2,), 3) == -1


# ============================================================
# 🚀 RUN ALL DEMOS
# ============================================================

def main() -> None:
    demo_01()
    demo_02()
    demo_03()


if __name__ == "__main__":
    main()
