from aocd import get_data
from part1 import all_loadouts, parse_boss, player_wins


def solve(data: str) -> int:
    boss_hp, boss_dmg, boss_armor = parse_boss(data)
    return max(
        cost
        for cost, dmg, arm in all_loadouts()
        if not player_wins(100, dmg, arm, boss_hp, boss_dmg, boss_armor)
    )


if __name__ == "__main__":
    assert not player_wins(6, 5, 5, 12, 7, 2)
    data = get_data(day=21, year=2015)
    print(solve(data))
