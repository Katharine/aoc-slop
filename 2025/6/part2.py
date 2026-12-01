from math import prod
from aocd import get_data


def solve(data: str) -> int:
    lines = data.splitlines()
    width = max(len(line) for line in lines)
    grid = [line.ljust(width) for line in lines]

    is_sep = [all(row[c] == " " for row in grid) for c in range(width)]

    total = 0
    c = 0
    while c < width:
        while c < width and is_sep[c]:
            c += 1
        if c >= width:
            break
        start = c
        while c < width and not is_sep[c]:
            c += 1
        end = c

        op = grid[-1][start:end].strip()
        nums = []
        for col in range(end - 1, start - 1, -1):
            col_str = "".join(row[col] for row in grid[:-1]).strip()
            assert col_str.isdigit(), f"Unexpected column digits: {col_str!r}"
            nums.append(int(col_str))

        if op == "+":
            total += sum(nums)
        elif op == "*":
            total += prod(nums)
        else:
            raise ValueError(f"Unknown op: {op!r}")

    return total


if __name__ == "__main__":
    example = """123 328  51 64 
 45 64  387 23 
  6 98  215 314
*   +   *   +  """
    assert solve(example) == 3263827, solve(example)

    data = get_data(day=6, year=2025)
    print(solve(data))
