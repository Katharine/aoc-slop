import itertools
import re
from aocd import get_data

EXAMPLE1 = """RL

AAA = (BBB, CCC)
BBB = (DDD, EEE)
CCC = (ZZZ, GGG)
DDD = (DDD, DDD)
EEE = (EEE, EEE)
GGG = (GGG, GGG)
ZZZ = (ZZZ, ZZZ)
"""

EXAMPLE2 = """LLR

AAA = (BBB, BBB)
BBB = (AAA, ZZZ)
ZZZ = (ZZZ, ZZZ)
"""


def parse(data: str):
    lines = data.strip().splitlines()
    instructions = lines[0].strip()
    network = {}
    for line in lines[2:]:
        node, left, right = re.findall(r"[A-Z0-9]+", line)
        network[node] = (left, right)
    return instructions, network


def solve(data: str) -> int:
    instructions, network = parse(data)
    cur = "AAA"
    steps = 0
    for step_dir in itertools.cycle(instructions):
        if cur == "ZZZ":
            return steps
        left, right = network[cur]
        cur = left if step_dir == "L" else right
        steps += 1
    raise RuntimeError("Unreachable")


if __name__ == "__main__":
    assert solve(EXAMPLE1) == 2
    assert solve(EXAMPLE2) == 6
    data = get_data(day=8, year=2023)
    print(solve(data))
