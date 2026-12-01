from fractions import Fraction
from functools import lru_cache
from aocd import get_data


def parse(text: str) -> dict[str, int | tuple[str, str, str]]:
    monkeys: dict[str, int | tuple[str, str, str]] = {}
    for line in text.strip().splitlines():
        name, job = line.split(": ")
        parts = job.split()
        if len(parts) == 1:
            monkeys[name] = int(parts[0])
        else:
            monkeys[name] = (parts[0], parts[1], parts[2])
    return monkeys


def solve(text: str) -> int:
    monkeys = parse(text)

    @lru_cache(maxsize=None)
    def eval_monkey(name: str) -> Fraction:
        job = monkeys[name]
        if isinstance(job, int):
            return Fraction(job)
        left, op, right = job
        a = eval_monkey(left)
        b = eval_monkey(right)
        if op == "+":
            return a + b
        if op == "-":
            return a - b
        if op == "*":
            return a * b
        if op == "/":
            return a / b
        raise ValueError(f"Unknown op: {op}")

    res = eval_monkey("root")
    assert res.denominator == 1, f"Non-integer result: {res}"
    return res.numerator


EXAMPLE = """\
root: pppw + sjmn
dbpl: 5
cczh: sllz + lgvd
zczc: 2
ptdq: humn - dvpt
dvpt: 3
lfqf: 4
humn: 5
ljgn: 2
sjmn: drzm * dbpl
sllz: 4
pppw: cczh / lfqf
lgvd: ljgn * ptdq
drzm: hmdt - zczc
hmdt: 32
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 152
    data = get_data(day=21, year=2022)
    print(solve(data))
