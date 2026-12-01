from aocd import get_data


def solve(data: str) -> int:
    positions = sorted(int(x) for x in data.strip().split(","))
    median = positions[len(positions) // 2]
    return sum(abs(x - median) for x in positions)


if __name__ == "__main__":
    example = "16,1,2,0,4,2,7,1,2,14"
    assert solve(example) == 37, f"Expected 37, got {solve(example)}"

    data = get_data(day=7, year=2021)
    print(solve(data))
