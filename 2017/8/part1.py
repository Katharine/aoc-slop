from collections import defaultdict
import operator
from aocd import get_data

OPS = {
    ">": operator.gt,
    "<": operator.lt,
    ">=": operator.ge,
    "<=": operator.le,
    "==": operator.eq,
    "!=": operator.ne,
}


def solve(data: str) -> int:
    regs: dict[str, int] = defaultdict(int)
    for line in data.strip().splitlines():
        reg, op, amt_str, _if, cond_reg, cmp_op, cond_val_str = line.split()
        amt = int(amt_str)
        cond_val = int(cond_val_str)
        # Ensure both registers exist in the dict
        _ = regs[reg]
        if OPS[cmp_op](regs[cond_reg], cond_val):
            if op == "inc":
                regs[reg] += amt
            elif op == "dec":
                regs[reg] -= amt
            else:
                raise ValueError(f"Unknown op: {op}")
    return max(regs.values())


EXAMPLE = """\
b inc 5 if a > 1
a inc 1 if b < 5
c dec -10 if a >= 1
c inc -20 if c == 10
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 1, f"Expected 1, got {solve(EXAMPLE)}"
    data = get_data(day=8, year=2017)
    print(solve(data))
