import math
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


def value_matches(val: int, ranges: list[tuple[int, int]]) -> bool:
    return any(lo <= val <= hi for lo, hi in ranges)


def determine_fields(data: str) -> tuple[dict[str, int], list[int]]:
    rules, my_ticket, nearby_tickets = parse(data)
    all_ranges = [r for ranges in rules.values() for r in ranges]

    valid_tickets = [
        ticket
        for ticket in nearby_tickets
        if all(value_matches(val, all_ranges) for val in ticket)
    ]
    valid_tickets.append(my_ticket)

    num_fields = len(my_ticket)
    candidates: dict[str, set[int]] = {}
    for name, ranges in rules.items():
        candidates[name] = {
            col
            for col in range(num_fields)
            if all(value_matches(ticket[col], ranges) for ticket in valid_tickets)
        }

    resolved: dict[str, int] = {}
    while len(resolved) < num_fields:
        progress = False
        # Field with a single candidate column
        for name, cols in list(candidates.items()):
            if len(cols) == 1:
                col = next(iter(cols))
                resolved[name] = col
                del candidates[name]
                for other_cols in candidates.values():
                    other_cols.discard(col)
                progress = True
        # Column with a single candidate field
        if not progress:
            for col in range(num_fields):
                matching = [name for name, cols in candidates.items() if col in cols]
                if len(matching) == 1:
                    name = matching[0]
                    resolved[name] = col
                    del candidates[name]
                    for other_cols in candidates.values():
                        other_cols.discard(col)
                    progress = True
        if not progress:
            raise RuntimeError(f"Ambiguous mapping remaining: {candidates}")

    return resolved, my_ticket


def solve(data: str) -> int:
    resolved, my_ticket = determine_fields(data)
    departure_vals = [
        my_ticket[col]
        for name, col in resolved.items()
        if name.startswith("departure")
    ]
    assert len(departure_vals) == 6, f"Expected 6 departure fields, got {len(departure_vals)}"
    return math.prod(departure_vals)


EXAMPLE = """\
class: 0-1 or 4-19
row: 0-5 or 8-19
seat: 0-13 or 16-19

your ticket:
11,12,13

nearby tickets:
3,9,18
15,1,5
5,14,9
"""


if __name__ == "__main__":
    ex_fields, ex_ticket = determine_fields(EXAMPLE)
    ex_values = {name: ex_ticket[col] for name, col in ex_fields.items()}
    assert ex_values == {"class": 12, "row": 11, "seat": 13}, ex_values

    data = get_data(day=16, year=2020)
    print(solve(data))
