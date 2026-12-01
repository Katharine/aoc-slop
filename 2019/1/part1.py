from aocd import get_data


def fuel_for_mass(mass: int) -> int:
    return mass // 3 - 2


def solve(data: str) -> int:
    return sum(fuel_for_mass(int(line)) for line in data.splitlines() if line.strip())


if __name__ == "__main__":
    assert fuel_for_mass(12) == 2
    assert fuel_for_mass(14) == 2
    assert fuel_for_mass(1969) == 654
    assert fuel_for_mass(100756) == 33583

    data = get_data(day=1, year=2019)
    print(solve(data))
