from collections import defaultdict, deque

from aocd import get_data

EXAMPLE = """COM)B
B)C
C)D
D)E
E)F
B)G
G)H
D)I
E)J
J)K
K)L"""


def solve(data: str) -> int:
    children: dict[str, list[str]] = defaultdict(list)
    for line in data.strip().splitlines():
        parent, child = line.strip().split(")")
        children[parent].append(child)

    total = 0
    queue = deque([("COM", 0)])
    while queue:
        node, depth = queue.popleft()
        total += depth
        for child in children[node]:
            queue.append((child, depth + 1))
    return total


if __name__ == "__main__":
    assert solve(EXAMPLE) == 42
    data = get_data(day=6, year=2019)
    print(solve(data))
