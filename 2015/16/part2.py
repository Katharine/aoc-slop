import re
from aocd import get_data

TARGET = {
    "children": 3,
    "cats": 7,
    "samoyeds": 2,
    "pomeranians": 3,
    "akitas": 0,
    "vizslas": 0,
    "goldfish": 5,
    "trees": 3,
    "cars": 2,
    "perfumes": 1,
}

GREATER_THAN = {"cats", "trees"}
FEWER_THAN = {"pomeranians", "goldfish"}


def parse(data: str) -> list[tuple[int, dict[str, int]]]:
    sues = []
    for line in data.splitlines():
        m = re.match(r"^Sue (\d+): (.+)$", line)
        assert m, f"Unexpected line: {line}"
        sue_num = int(m.group(1))
        props = {}
        for item in m.group(2).split(", "):
            k, v = item.split(": ")
            assert k in TARGET, f"Unknown property: {k}"
            props[k] = int(v)
        sues.append((sue_num, props))
    return sues


def matches_prop(k: str, v: int) -> bool:
    if k in GREATER_THAN:
        return v > TARGET[k]
    if k in FEWER_THAN:
        return v < TARGET[k]
    return v == TARGET[k]


def solve(data: str) -> int:
    matches = [
        sue_num
        for sue_num, props in parse(data)
        if all(matches_prop(k, v) for k, v in props.items())
    ]
    assert len(matches) == 1, f"Expected 1 match, got {matches}"
    return matches[0]


if __name__ == "__main__":
    data = get_data(day=16, year=2015)
    print(solve(data))
