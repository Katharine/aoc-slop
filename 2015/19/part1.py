from aocd import get_data


def parse(text: str) -> tuple[list[tuple[str, str]], str]:
    blocks = text.strip().split("\n\n")
    rules = []
    for line in blocks[0].splitlines():
        src, dst = line.split(" => ")
        rules.append((src, dst))
    molecule = blocks[1].strip()
    return rules, molecule


def solve(text: str) -> int:
    rules, molecule = parse(text)
    distinct = set()
    for src, dst in rules:
        start = 0
        while True:
            idx = molecule.find(src, start)
            if idx == -1:
                break
            distinct.add(molecule[:idx] + dst + molecule[idx + len(src) :])
            start = idx + 1
    return len(distinct)


if __name__ == "__main__":
    ex1 = "H => HO\nH => OH\nO => HH\n\nHOH"
    assert solve(ex1) == 4, solve(ex1)
    ex2 = "H => HO\nH => OH\nO => HH\n\nHOHOHO"
    assert solve(ex2) == 7, solve(ex2)

    data = get_data(day=19, year=2015)
    print(solve(data))
