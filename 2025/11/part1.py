from functools import lru_cache
from aocd import get_data


def parse(text: str) -> dict[str, list[str]]:
    graph: dict[str, list[str]] = {}
    for line in text.strip().splitlines():
        src, dsts = line.split(":")
        graph[src.strip()] = dsts.split()
    return graph


def solve(text: str) -> int:
    graph = parse(text)

    # Check for cycles reachable from "you"
    state: dict[str, int] = {}

    @lru_cache(maxsize=None)
    def count_paths(node: str) -> int:
        if node == "out":
            return 1
        state[node] = 1
        total = 0
        for nxt in graph.get(node, ()):
            if state.get(nxt) == 1:
                raise ValueError(f"Cycle detected involving {node} -> {nxt}")
            total += count_paths(nxt)
        state[node] = 2
        return total

    return count_paths("you")


EXAMPLE = """\
aaa: you hhh
you: bbb ccc
bbb: ddd eee
ccc: ddd eee fff
ddd: ggg
eee: out
fff: out
ggg: out
hhh: ccc fff iii
iii: out
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 5, f"Expected 5, got {solve(EXAMPLE)}"
    data = get_data(day=11, year=2025)
    print(solve(data))
