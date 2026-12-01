from aocd import get_data

EXAMPLE = """\
vJrwpWtwJgWrhcsFMMfFFhFp
jqHRNqRjqzjGDLGLrsFMfFZSrLrFZsSL
PmmdzqPrVvPwwTWBwg
wMqvLMZHhHMvwLHjbvcjnnSBnvTQFn
ttgJtRGJQctTZtZT
CrZsJsPPZsGzwwsLwLmpwMDw"""


def priority(item: str) -> int:
    if "a" <= item <= "z":
        return ord(item) - ord("a") + 1
    if "A" <= item <= "Z":
        return ord(item) - ord("A") + 27
    raise ValueError(f"Invalid item: {item!r}")


def solve(data: str) -> int:
    lines = [line for line in data.splitlines() if line]
    assert len(lines) % 3 == 0
    total = 0
    for i in range(0, len(lines), 3):
        common = set(lines[i]) & set(lines[i + 1]) & set(lines[i + 2])
        assert len(common) == 1, f"Expected 1 common badge, got {common}"
        total += priority(next(iter(common)))
    return total


if __name__ == "__main__":
    assert solve(EXAMPLE) == 70
    data = get_data(day=3, year=2022)
    print(solve(data))
