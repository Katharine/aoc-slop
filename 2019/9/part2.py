from aocd import get_data
from part1 import parse, run_intcode


def solve(data: str) -> int:
    outputs = run_intcode(parse(data), [2])
    assert len(outputs) == 1, f"Expected 1 output, got {outputs}"
    return outputs[0]


if __name__ == "__main__":
    data = get_data(day=9, year=2019)
    print(solve(data))
