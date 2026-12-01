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


def normalize(pots: set[int]) -> tuple[int, tuple[int, ...]]:
    lo = min(pots)
    return lo, tuple(sorted(p - lo for p in pots))


def solve(text: str, generations: int = 50_000_000_000) -> int:
    pots, plant_rules = parse(text)
    seen: dict[tuple[int, ...], tuple[int, int]] = {}

    for gen in range(generations):
        if not pots:
            return 0
        lo, shape = normalize(pots)
        if shape in seen:
            prev_gen, prev_lo = seen[shape]
            period = gen - prev_gen
            shift_per_period = lo - prev_lo
            remaining = generations - gen
            full_periods, rem = divmod(remaining, period)
            for _ in range(rem):
                pots = step(pots, plant_rules)
            return sum(pots) + full_periods * shift_per_period * len(pots)
        seen[shape] = (gen, lo)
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
    assert solve(data, 20) == 2840
    # Cross-check cycle fast-forward against direct simulation at gen 500
    pots_direct, rules = parse(data)
    for _ in range(500):
        pots_direct = step(pots_direct, rules)
    assert solve(data, 500) == sum(pots_direct)
    print(solve(data, 50_000_000_000))
