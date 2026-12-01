import heapq
import re
from collections import defaultdict
from aocd import get_data

LINE_RE = re.compile(r"Step ([A-Z]) must be finished before step ([A-Z]) can begin\.")


def solve(data: str) -> str:
    prereqs: dict[str, set[str]] = defaultdict(set)
    dependents: dict[str, set[str]] = defaultdict(set)
    nodes: set[str] = set()

    for line in data.strip().splitlines():
        m = LINE_RE.fullmatch(line.strip())
        assert m is not None, f"Unexpected line: {line}"
        u, v = m.group(1), m.group(2)
        nodes.add(u)
        nodes.add(v)
        prereqs[v].add(u)
        dependents[u].add(v)

    ready = [n for n in nodes if not prereqs[n]]
    heapq.heapify(ready)

    order: list[str] = []
    while ready:
        cur = heapq.heappop(ready)
        order.append(cur)
        for nxt in dependents[cur]:
            prereqs[nxt].remove(cur)
            if not prereqs[nxt]:
                heapq.heappush(ready, nxt)

    assert len(order) == len(nodes), f"Cycle detected: {len(order)} != {len(nodes)}"
    return "".join(order)


EXAMPLE = """\
Step C must be finished before step A can begin.
Step C must be finished before step F can begin.
Step A must be finished before step B can begin.
Step A must be finished before step D can begin.
Step B must be finished before step E can begin.
Step D must be finished before step E can begin.
Step F must be finished before step E can begin.
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == "CABDFE", f"Example failed: {solve(EXAMPLE)}"
    data = get_data(day=7, year=2018)
    print(solve(data))
