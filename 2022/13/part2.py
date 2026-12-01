from functools import cmp_to_key
import json
from aocd import get_data

from part1 import EXAMPLE, compare


def solve(data: str) -> int:
    packets = [json.loads(line) for line in data.splitlines() if line.strip()]
    div1 = [[2]]
    div2 = [[6]]
    packets.extend([div1, div2])
    packets.sort(key=cmp_to_key(compare))
    idx1 = packets.index(div1) + 1
    idx2 = packets.index(div2) + 1
    return idx1 * idx2


if __name__ == "__main__":
    assert solve(EXAMPLE) == 140
    data = get_data(day=13, year=2022)
    print(solve(data))
