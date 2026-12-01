from aocd import get_data


def solve(data: str) -> int:
    lines = data.strip().splitlines()
    earliest = int(lines[0])
    buses = [int(x) for x in lines[1].split(",") if x != "x"]
    wait, bus_id = min(((-earliest) % b, b) for b in buses)
    return wait * bus_id


if __name__ == "__main__":
    example = """939
7,13,x,x,59,x,31,19"""
    assert solve(example) == 295

    data = get_data(day=13, year=2020)
    print(solve(data))
