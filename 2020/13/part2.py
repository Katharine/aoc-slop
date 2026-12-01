import math
from aocd import get_data


def solve_schedule(schedule: str) -> int:
    constraints = [
        (offset, int(token))
        for offset, token in enumerate(schedule.strip().split(","))
        if token != "x"
    ]

    t = 0
    step = 1
    for offset, bus_id in constraints:
        rem = (-offset) % bus_id
        g = math.gcd(step, bus_id)
        if (rem - t) % g != 0:
            raise ValueError("No solution exists for the given schedule")
        m1 = step // g
        m2 = bus_id // g
        k = ((rem - t) // g * pow(m1, -1, m2)) % m2
        step = m1 * bus_id
        t = (t + m1 * g * k) % step

    for offset, bus_id in constraints:
        assert (t + offset) % bus_id == 0

    return t


def solve(data: str) -> int:
    lines = data.strip().splitlines()
    return solve_schedule(lines[-1])


if __name__ == "__main__":
    assert solve_schedule("7,13,x,x,59,x,31,19") == 1068781
    assert solve_schedule("17,x,13,19") == 3417
    assert solve_schedule("67,7,59,61") == 754018
    assert solve_schedule("67,x,7,59,61") == 779210
    assert solve_schedule("67,7,x,59,61") == 1261476
    assert solve_schedule("1789,37,47,1889") == 1202161486

    data = get_data(day=13, year=2020)
    print(solve(data))
