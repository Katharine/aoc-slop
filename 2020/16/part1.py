import re
from aocd import get_data


def parse(data: str):
    rules_block, my_block, nearby_block = data.strip().split("\n\n")
    rules: dict[str, list[tuple[int, int]]] = {}
    for line in rules_block.splitlines():
        name, rest = line.split(": ")
        ranges = [(int(lo), int(hi)) for lo, hi in re.findall(r"(\d+)-(\d+)", rest)]
        rules[name] = ranges

    my_ticket = [int(x) for x in my_block.splitlines()[1].split(",")]
    nearby_tickets = [
        [int(x) for x in line.split(",")]
        for line in nearby_block.splitlines()[1:]
    ]
    return rules, my_ticket, nearby_tickets


def solve(data: str) -> int:
    rules, _, nearby_tickets = parse(data)
    all_ranges = [r for ranges in rules.values() for r in ranges]
    error_rate = 0
    for ticket in nearby_tickets:
        for val in ticket:
            if not any(lo <= val <= hi for lo, hi in all_ranges):
                error_rate += val
    return error_rate


EXAMPLE = """\
class: 1-3 or 5-7
row: 6-11 or 33-44
seat: 13-40 or 45-50

your ticket:
7,1,14

nearby tickets:
7,3,47
40,4,50
55,2,20
38,6,12
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 71, f"Expected 71, got {solve(EXAMPLE)}"
    data = get_data(day=16, year=2020)
    print(solve(data))
