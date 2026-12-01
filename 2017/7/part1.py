import re
from aocd import get_data

EXAMPLE = """pbga (66)
xhth (57)
ebii (61)
havc (66)
ktlj (57)
fwft (72) -> ktlj, cntj, xhth
qoyq (66)
padx (45) -> pbga, havc, qoyq
tknk (41) -> ugml, padx, fwft
jptl (61)
ugml (68) -> gyxo, ebii, jptl
gyxo (61)
cntj (57)
"""


def parse(text: str) -> tuple[dict[str, int], dict[str, list[str]]]:
    weights: dict[str, int] = {}
    children: dict[str, list[str]] = {}
    for line in text.strip().splitlines():
        m = re.match(r"^(\w+)\s+\((\d+)\)(?:\s+->\s+(.+))?$", line.strip())
        if not m:
            raise ValueError(f"Cannot parse line: {line!r}")
        name, weight, rest = m.group(1), int(m.group(2)), m.group(3)
        weights[name] = weight
        children[name] = [c.strip() for c in rest.split(",")] if rest else []
    return weights, children


def solve(text: str) -> str:
    weights, children = parse(text)
    all_children = {c for kids in children.values() for c in kids}
    roots = set(weights.keys()) - all_children
    assert len(roots) == 1, f"Expected 1 root, got {roots}"
    return next(iter(roots))


if __name__ == "__main__":
    assert solve(EXAMPLE) == "tknk"
    data = get_data(day=7, year=2017)
    print(solve(data))
