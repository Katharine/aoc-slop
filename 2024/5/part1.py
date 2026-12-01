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


def solve(data: str) -> int:
    rules, updates = parse(data)
    total = 0
    for update in updates:
        assert len(update) == len(set(update)), "Duplicate page in update"
        assert len(update) % 2 == 1, "Even length update"
        if is_valid(update, rules):
            total += update[len(update) // 2]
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
    assert solve(EXAMPLE) == 143, f"Expected 143, got {solve(EXAMPLE)}"
    data = get_data(day=5, year=2024)
    print(solve(data))
