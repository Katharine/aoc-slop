from part1 import simulate


def solve(data: str) -> int:
    elf_ap = 4
    while True:
        res = simulate(data, elf_ap=elf_ap, stop_on_elf_death=True)
        if res is not None and res[3] == "E":
            return res[2]
        elf_ap += 1


if __name__ == "__main__":
    from aocd import get_data

    data = get_data(day=15, year=2018)
    print(solve(data))
