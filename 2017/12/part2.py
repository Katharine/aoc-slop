from collections import deque

from aocd import get_data


def parse(data: str) -> dict[int, set[int]]:
    graph: dict[int, set[int]] = {}
    for line in data.splitlines():
        line = line.strip()
        if not line:
            continue
        left, right = line.split(" <-> ")
        node = int(left)
        neighbors = [int(x.strip()) for x in right.split(",")]
        graph.setdefault(node, set()).update(neighbors)
        for nb in neighbors:
            graph.setdefault(nb, set()).add(node)
    return graph


def solve(data: str) -> int:
    graph = parse(data)
    visited: set[int] = set()
    groups = 0
    for start in graph:
        if start in visited:
            continue
        groups += 1
        visited.add(start)
        queue = deque([start])
        while queue:
            curr = queue.popleft()
            for nb in graph[curr]:
                if nb not in visited:
                    visited.add(nb)
                    queue.append(nb)
    return groups


EXAMPLE = """\
0 <-> 2
1 <-> 1
2 <-> 0, 3, 4
3 <-> 2, 4
4 <-> 2, 3, 6
5 <-> 6
6 <-> 4, 5
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 2
    data = get_data(day=12, year=2017)
    print(solve(data))
