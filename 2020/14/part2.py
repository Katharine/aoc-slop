import re
from aocd import get_data

EXAMPLE = """\
mask = 000000000000000000000000000000X1001X
mem[42] = 100
mask = 00000000000000000000000000000000X0XX
mem[26] = 1
"""


def solve(data: str) -> int:
    mem: dict[int, int] = {}
    or_mask = 0
    clear_floating_mask = (1 << 36) - 1
    floating_offsets = [0]

    for line in data.strip().splitlines():
        if line.startswith("mask = "):
            mask = line.split(" = ", 1)[1]
            or_mask = int(mask.replace("X", "0"), 2)
            clear_floating_mask = int(mask.replace("0", "1").replace("X", "0"), 2)
            floating_offsets = [0]
            for i, ch in enumerate(mask):
                if ch == "X":
                    bit = 1 << (35 - i)
                    floating_offsets.extend([o | bit for o in floating_offsets])
        else:
            m = re.fullmatch(r"mem\[(\d+)\] = (\d+)", line)
            assert m is not None, f"Unexpected line: {line}"
            addr = int(m.group(1))
            val = int(m.group(2))
            base = (addr | or_mask) & clear_floating_mask
            for offset in floating_offsets:
                mem[base | offset] = val

    return sum(mem.values())


if __name__ == "__main__":
    assert solve(EXAMPLE) == 208
    data = get_data(day=14, year=2020)
    print(solve(data))
