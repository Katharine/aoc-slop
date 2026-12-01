from aocd import get_data


def fuel_cost(positions: list[int], target: int) -> int:
    total = 0
    for x in positions:
        d = abs(x - target)
        total += d * (d + 1) // 2
    return total


def solve(data: str) -> int:
    positions = [int(x) for x in data.strip().split(",")]
    mean_floor = sum(positions) // len(positions)
    return min(fuel_cost(positions, mean_floor), fuel_cost(positions, mean_floor + 1))


if __name__ == "__main__":
    example = "16,1,2,0,4,2,7,1,2,14"
    example_positions = [int(x) for x in example.split(",")]
    assert fuel_cost(example_positions, 2) == 206
    assert fuel_cost(example_positions, 5) == 168
    assert solve(example) == 168, f"Expected 168, got {solve(example)}"

    data = get_data(day=7, year=2021)
    print(solve(data))
