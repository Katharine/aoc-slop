from aocd import get_data


def parse(text: str) -> tuple[set[int], set[str]]:
    lines = [line.strip() for line in text.strip().splitlines() if line.strip()]
    initial_str = lines[0].split("initial state:", 1)[1].strip()
    pots = {i for i, ch in enumerate(initial_str) if ch == "#"}
    plant_rules: set[str] = set()
    for line in lines[1:]:
        pattern, result = [part.strip() for part in line.split("=>")]
        if result == "#":
            plant_rules.add(pattern)
    assert "....." not in plant_rules, "Infinite plant growth rule detected"
    return pots, plant_rules


def step(pots: set[int], plant_rules: set[str]) -> set[int]:
    if not pots:
        return set()
    lo = min(pots) - 2
    hi = max(pots) + 2
    next_pots: set[int] = set()
    for i in range(lo, hi + 1):
        pattern = "".join("#" if j in pots else "." for j in range(i - 2, i + 3))
        if pattern in plant_rules:
            next_pots.add(i)
    return next_pots


def solve(text: str, generations: int = 20) -> int:
    pots, plant_rules = parse(text)
    for _ in range(generations):
        pots = step(pots, plant_rules)
    return sum(pots)


EXAMPLE = """\
initial state: #..#.#..##......###...###

...## => #
..#.. => #
.#... => #
.#.#. => #
.#.## => #
.##.. => #
.#### => #
#.#.# => #
#.### => #
##.#. => #
##.## => #
###.. => #
###.# => #
####. => #
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, 20) == 325
    data = get_data(day=12, year=2018)
    print(solve(data, 20))
