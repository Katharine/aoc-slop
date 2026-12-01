import re
from aocd import get_data

EXAMPLE = """\
mask = XXXXXXXXXXXXXXXXXXXXXXXXXXXXX1XXXX0X
mem[8] = 11
mem[7] = 101
mem[8] = 0
"""


def solve(data: str) -> int:
    mem: dict[int, int] = {}
    or_mask = 0
    and_mask = (1 << 36) - 1
    for line in data.strip().splitlines():
        if line.startswith("mask = "):
            mask = line.split(" = ", 1)[1]
            or_mask = int(mask.replace("X", "0"), 2)
            and_mask = int(mask.replace("X", "1"), 2)
        else:
            m = re.fullmatch(r"mem\[(\d+)\] = (\d+)", line)
            assert m is not None, f"Unexpected line: {line}"
            addr = int(m.group(1))
            val = int(m.group(2))
            mem[addr] = (val | or_mask) & and_mask
    return sum(mem.values())


if __name__ == "__main__":
    assert solve(EXAMPLE) == 165
    data = get_data(day=14, year=2020)
    print(solve(data))
