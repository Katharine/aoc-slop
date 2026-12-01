from aocd import get_data


def total_fuel_for_mass(mass: int) -> int:
    total = 0
    while True:
        fuel = mass // 3 - 2
        if fuel <= 0:
            break
        total += fuel
        mass = fuel
    return total


def solve(data: str) -> int:
    return sum(total_fuel_for_mass(int(line)) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    assert total_fuel_for_mass(14) == 2
    assert total_fuel_for_mass(1969) == 966
    assert total_fuel_for_mass(100756) == 50346

    data = get_data(day=1, year=2019)
    print(solve(data))
