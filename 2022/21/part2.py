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
    def has_humn(name: str) -> bool:
        if name == "humn":
            return True
        job = monkeys[name]
        if isinstance(job, int):
            return False
        left, _, right = job
        return has_humn(left) or has_humn(right)

    @lru_cache(maxsize=None)
    def eval_const(name: str) -> Fraction:
        job = monkeys[name]
        if isinstance(job, int):
            return Fraction(job)
        left, op, right = job
        a = eval_const(left)
        b = eval_const(right)
        if op == "+":
            return a + b
        if op == "-":
            return a - b
        if op == "*":
            return a * b
        if op == "/":
            return a / b
        raise ValueError(f"Unknown op: {op}")

    def solve_for(name: str, target: Fraction) -> Fraction:
        if name == "humn":
            return target
        job = monkeys[name]
        assert isinstance(job, tuple)
        left, op, right = job
        left_has = has_humn(left)
        right_has = has_humn(right)
        assert left_has != right_has, f"Ambiguous humn dependency at {name}"

        if left_has:
            rval = eval_const(right)
            if op == "+":
                return solve_for(left, target - rval)
            if op == "-":
                return solve_for(left, target + rval)
            if op == "*":
                return solve_for(left, target / rval)
            if op == "/":
                return solve_for(left, target * rval)
        else:
            lval = eval_const(left)
            if op == "+":
                return solve_for(right, target - lval)
            if op == "-":
                return solve_for(right, lval - target)
            if op == "*":
                return solve_for(right, target / lval)
            if op == "/":
                return solve_for(right, lval / target)
        raise ValueError(f"Unknown op: {op}")

    root_job = monkeys["root"]
    assert isinstance(root_job, tuple)
    left, _, right = root_job
    if has_humn(left) and not has_humn(right):
        ans = solve_for(left, eval_const(right))
    elif has_humn(right) and not has_humn(left):
        ans = solve_for(right, eval_const(left))
    else:
        raise ValueError("Unexpected humn dependency at root")

    assert ans.denominator == 1, f"Non-integer solution: {ans}"
    result = ans.numerator

    # Double-check by forward evaluation with humn = result
    monkeys["humn"] = result
    eval_const.cache_clear()
    assert eval_const(left) == eval_const(right), (
        f"Verification failed: {eval_const(left)} != {eval_const(right)}"
    )
    return result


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
    assert solve(EXAMPLE) == 301
    data = get_data(day=21, year=2022)
    print(solve(data))
