from aocd import get_data


def solve(text: str) -> int:
    depths = [int(line) for line in text.splitlines() if line.strip()]
    return sum(b > a for a, b in zip(depths, depths[1:]))


if __name__ == "__main__":
    example = """199
200
208
210
200
207
240
269
260
263
"""
    assert solve(example) == 7
    print(solve(get_data(day=1, year=2021)))
