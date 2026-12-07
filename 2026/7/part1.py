import re
from aocd import get_data

EXAMPLE = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""

AT_RE = re.compile(r"^([A-Z]+) is at (-?\d+),(-?\d+)$")
FROM_RE = re.compile(r"^([A-Z]+) is ([+-]?\d+),([+-]?\d+) from ([A-Z]+)$")
BETWEEN_RE = re.compile(r"^([A-Z]+) is between ([A-Z]+) and ([A-Z]+)$")


def parse_rules(text: str) -> list[tuple]:
    rules = []
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if m := AT_RE.match(line):
            rules.append(("at", m[1], int(m[2]), int(m[3])))
        elif m := FROM_RE.match(line):
            rules.append(("from", m[1], int(m[2]), int(m[3]), m[4]))
        elif m := BETWEEN_RE.match(line):
            rules.append(("between", m[1], m[2], m[3]))
        else:
            raise ValueError(f"Unrecognized line: {line!r}")
    return rules


def solve(text: str) -> str:
    rules = parse_rules(text)
    coords: dict[str, tuple[int, int]] = {}
    changed = True
    while changed:
        changed = False
        for rule in rules:
            kind = rule[0]
            if kind == "at":
                _, name, x, y = rule
                val = (x, y)
            elif kind == "from":
                _, name, dx, dy, base = rule
                if base not in coords:
                    continue
                bx, by = coords[base]
                val = (bx + dx, by + dy)
            else:
                _, name, a, b = rule
                if a not in coords or b not in coords:
                    continue
                ax, ay = coords[a]
                bx, by = coords[b]
                val = ((ax + bx) // 2, (ay + by) // 2)

            if name not in coords:
                coords[name] = val
                changed = True
            elif coords[name] != val:
                raise ValueError(f"Conflict for {name}: {coords[name]} vs {val}")

    sx, sy = coords["SHOVEL"]
    return f"{sx},{sy}"


if __name__ == "__main__":
    ex = solve(EXAMPLE)
    assert ex == "10185,13797", f"Example failed: {ex}"
    data = get_data(day=7, year=2026)
    print(solve(data))
