import re
from aocd import get_data

OPCODES = {
    "addr": lambda r, a, b: r[a] + r[b],
    "addi": lambda r, a, b: r[a] + b,
    "mulr": lambda r, a, b: r[a] * r[b],
    "muli": lambda r, a, b: r[a] * b,
    "banr": lambda r, a, b: r[a] & r[b],
    "bani": lambda r, a, b: r[a] & b,
    "borr": lambda r, a, b: r[a] | r[b],
    "bori": lambda r, a, b: r[a] | b,
    "setr": lambda r, a, b: r[a],
    "seti": lambda r, a, b: a,
    "gtir": lambda r, a, b: 1 if a > r[b] else 0,
    "gtri": lambda r, a, b: 1 if r[a] > b else 0,
    "gtrr": lambda r, a, b: 1 if r[a] > r[b] else 0,
    "eqir": lambda r, a, b: 1 if a == r[b] else 0,
    "eqri": lambda r, a, b: 1 if r[a] == b else 0,
    "eqrr": lambda r, a, b: 1 if r[a] == r[b] else 0,
}


def exec_op(name: str, regs: list[int], a: int, b: int, c: int) -> list[int] | None:
    if not (0 <= c < 4):
        return None
    out = list(regs)
    try:
        out[c] = OPCODES[name](regs, a, b)
    except IndexError:
        return None
    return out


def parse_samples(text: str) -> list[tuple[list[int], tuple[int, int, int, int], list[int]]]:
    pattern = re.compile(
        r"Before:\s*\[(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\]\n"
        r"(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\n"
        r"After:\s*\[(\d+),\s*(\d+),\s*(\d+),\s*(\d+)\]"
    )
    samples = []
    for m in pattern.finditer(text):
        nums = [int(x) for x in m.groups()]
        before = nums[0:4]
        instr = (nums[4], nums[5], nums[6], nums[7])
        after = nums[8:12]
        samples.append((before, instr, after))
    return samples


def matching_opcodes(
    before: list[int], instr: tuple[int, int, int, int], after: list[int]
) -> set[str]:
    _, a, b, c = instr
    return {name for name in OPCODES if exec_op(name, before, a, b, c) == after}


def solve(text: str) -> int:
    samples = parse_samples(text)
    return sum(1 for before, instr, after in samples if len(matching_opcodes(before, instr, after)) >= 3)


if __name__ == "__main__":
    example = """Before: [3, 2, 1, 1]
9 2 1 2
After:  [3, 2, 2, 1]
"""
    ex_samples = parse_samples(example)
    assert len(ex_samples) == 1
    ex_matches = matching_opcodes(*ex_samples[0])
    assert ex_matches == {"mulr", "addi", "seti"}, ex_matches
    assert solve(example) == 1

    data = get_data(day=16, year=2018)
    print(f"Samples parsed: {len(parse_samples(data))}")
    print(f"Before occurrences: {data.count('Before:')}")
    print(solve(data))
