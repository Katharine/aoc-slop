from collections import defaultdict, deque
from aocd import get_data


def parse(data: str):
    rules_part, updates_part = data.strip().split("\n\n")
    rules = set()
    for line in rules_part.splitlines():
        x, y = map(int, line.split("|"))
        rules.add((x, y))
    updates = [list(map(int, line.split(","))) for line in updates_part.splitlines()]
    return rules, updates


def is_valid(update: list[int], rules: set[tuple[int, int]]) -> bool:
    for i in range(len(update)):
        for j in range(i + 1, len(update)):
            if (update[j], update[i]) in rules:
                return False
    return True


def topo_sort(update: list[int], rules: set[tuple[int, int]]) -> list[int]:
    pages = set(update)
    adj = defaultdict(list)
    indegree = {p: 0 for p in pages}
    for x, y in rules:
        if x in pages and y in pages:
            adj[x].append(y)
            indegree[y] += 1

    queue = deque(p for p, deg in indegree.items() if deg == 0)
    result = []
    while queue:
        assert len(queue) == 1, "Ordering not unique"
        node = queue.popleft()
        result.append(node)
        for nxt in adj[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)

    assert len(result) == len(update), "Cycle detected in induced subgraph"
    return result


def solve(data: str) -> int:
    rules, updates = parse(data)
    total = 0
    for update in updates:
        if not is_valid(update, rules):
            fixed = topo_sort(update, rules)
            assert is_valid(fixed, rules)
            total += fixed[len(fixed) // 2]
    return total


EXAMPLE = """\
47|53
97|13
97|61
97|47
75|29
61|13
75|53
29|13
97|29
53|29
61|53
97|53
61|29
47|13
75|47
97|75
47|61
75|61
47|29
75|13
53|13

75,47,61,53,29
97,61,53,29,13
75,29,13
75,97,47,61,53
61,13,29
97,13,75,29,47
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 123, f"Expected 123, got {solve(EXAMPLE)}"
    data = get_data(day=5, year=2024)
    print(solve(data))
