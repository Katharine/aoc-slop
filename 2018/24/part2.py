from aocd import get_data
from part1 import EXAMPLE, parse, simulate


def run_with_boost(data: str, boost: int) -> tuple[str | None, int]:
    groups = parse(data)
    for g in groups:
        if g.army == "Immune System":
            g.attack_damage += boost
    return simulate(groups)


def solve(data: str) -> int:
    boost = 1
    while True:
        winner, remaining = run_with_boost(data, boost)
        if winner == "Immune System":
            return remaining
        boost += 1


if __name__ == "__main__":
    assert run_with_boost(EXAMPLE, 1570) == ("Immune System", 51)
    assert solve(EXAMPLE) == 51
    data = get_data(day=24, year=2018)
    print(solve(data))
