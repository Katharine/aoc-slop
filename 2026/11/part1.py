import re
from aocd import get_data

LINE_RE = re.compile(
    r"^acc = (?:(acc) \+ (-?\d+)|(-?\d+) - (acc))(?: if acc ([<>]) (-?\d+))?$"
)


def solve(text: str, initial_acc: int = 2026) -> int:
    acc = initial_acc
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"Unrecognized instruction: {line!r}")
        is_add, add_x, sub_x, _, cmp_op, cmp_y = m.groups()
        if cmp_op is not None:
            y = int(cmp_y)
            if cmp_op == "<" and not (acc < y):
                continue
            if cmp_op == ">" and not (acc > y):
                continue
        if is_add is not None:
            acc = acc + int(add_x)
        else:
            acc = int(sub_x) - acc
    return acc


EXAMPLE = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, 2026) == 3545, f"Got {solve(EXAMPLE, 2026)}"
    data = get_data(day=11, year=2026)
    print(solve(data, 2026))
