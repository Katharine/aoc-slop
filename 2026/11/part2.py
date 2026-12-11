import re
from aocd import get_data

LINE_RE = re.compile(
    r"^acc = (?:(acc) \+ (-?\d+)|(-?\d+) - (acc))(?: if acc ([<>]) (-?\d+))?$"
)


def parse_instructions(text: str):
    insts = []
    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        m = LINE_RE.match(line)
        if not m:
            raise ValueError(f"Unrecognized instruction: {line!r}")
        is_add, add_x, sub_x, _, cmp_op, cmp_y = m.groups()
        op = "add" if is_add is not None else "sub"
        x = int(add_x if is_add is not None else sub_x)
        y = int(cmp_y) if cmp_y is not None else None
        insts.append((op, x, cmp_op, y))
    return insts


def merge_intervals(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]:
    if not intervals:
        return []
    intervals.sort()
    merged = [intervals[0]]
    for lo, hi in intervals[1:]:
        prev_lo, prev_hi = merged[-1]
        if lo <= prev_hi + 1:
            if hi > prev_hi:
                merged[-1] = (prev_lo, hi)
        else:
            merged.append((lo, hi))
    return merged


def preimage_intervals(
    intervals: list[tuple[int, int]], op: str, x: int, cmp_op: str | None, y: int | None
) -> list[tuple[int, int]]:
    out: list[tuple[int, int]] = []
    for a, b in intervals:
        if cmp_op is None:
            if op == "add":
                out.append((a - x, b - x))
            else:
                out.append((x - b, x - a))
        elif cmp_op == "<":
            # False branch: z >= y
            lo_f = max(a, y)
            if lo_f <= b:
                out.append((lo_f, b))
            # True branch: z <= y - 1
            if op == "add":
                lo_t, hi_t = a - x, min(b - x, y - 1)
            else:
                lo_t, hi_t = x - b, min(x - a, y - 1)
            if lo_t <= hi_t:
                out.append((lo_t, hi_t))
        else:  # cmp_op == ">"
            # False branch: z <= y
            hi_f = min(b, y)
            if a <= hi_f:
                out.append((a, hi_f))
            # True branch: z >= y + 1
            if op == "add":
                lo_t, hi_t = max(a - x, y + 1), b - x
            else:
                lo_t, hi_t = max(x - b, y + 1), x - a
            if lo_t <= hi_t:
                out.append((lo_t, hi_t))
    return merge_intervals(out)


def solve_intervals(text: str, target: int = 2026) -> list[tuple[int, int]]:
    insts = parse_instructions(text)
    intervals = [(target, target)]
    for op, x, cmp_op, y in reversed(insts):
        intervals = preimage_intervals(intervals, op, x, cmp_op, y)
    return intervals


def solve(text: str, target: int = 2026) -> int:
    intervals = solve_intervals(text, target)
    return sum(hi - lo + 1 for lo, hi in intervals)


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

EXPECTED_EXAMPLE_IDS = {
    412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
    448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
    478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507,
}


if __name__ == "__main__":
    ex_intervals = solve_intervals(EXAMPLE, 2026)
    ex_ids = {z for lo, hi in ex_intervals for z in range(lo, hi + 1)}
    assert ex_ids == EXPECTED_EXAMPLE_IDS, f"Mismatch: {ex_ids ^ EXPECTED_EXAMPLE_IDS}"
    assert solve(EXAMPLE, 2026) == 40

    data = get_data(day=11, year=2026)
    print(solve(data, 2026))
