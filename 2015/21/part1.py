from itertools import combinations
from aocd import get_data

WEAPONS = [
    ("Dagger", 8, 4, 0),
    ("Shortsword", 10, 5, 0),
    ("Warhammer", 25, 6, 0),
    ("Longsword", 40, 7, 0),
    ("Greataxe", 74, 8, 0),
]

ARMORS = [
    ("None", 0, 0, 0),
    ("Leather", 13, 0, 1),
    ("Chainmail", 31, 0, 2),
    ("Splintmail", 53, 0, 3),
    ("Bandedmail", 75, 0, 4),
    ("Platemail", 102, 0, 5),
]

RINGS = [
    ("Damage +1", 25, 1, 0),
    ("Damage +2", 50, 2, 0),
    ("Damage +3", 100, 3, 0),
    ("Defense +1", 20, 0, 1),
    ("Defense +2", 40, 0, 2),
    ("Defense +3", 80, 0, 3),
]


def parse_boss(data: str) -> tuple[int, int, int]:
    stats = {}
    for line in data.strip().splitlines():
        key, val = line.split(": ")
        stats[key] = int(val)
    return stats["Hit Points"], stats["Damage"], stats["Armor"]


def player_wins(
    player_hp: int,
    player_dmg: int,
    player_armor: int,
    boss_hp: int,
    boss_dmg: int,
    boss_armor: int,
) -> bool:
    p_hit = max(1, player_dmg - boss_armor)
    b_hit = max(1, boss_dmg - player_armor)
    turns_to_kill_boss = (boss_hp + p_hit - 1) // p_hit
    turns_to_kill_player = (player_hp + b_hit - 1) // b_hit
    return turns_to_kill_boss <= turns_to_kill_player


def all_loadouts():
    ring_combos = [()] + [(r,) for r in RINGS] + list(combinations(RINGS, 2))
    for weapon in WEAPONS:
        for armor in ARMORS:
            for rings in ring_combos:
                items = (weapon, armor, *rings)
                cost = sum(item[1] for item in items)
                dmg = sum(item[2] for item in items)
                arm = sum(item[3] for item in items)
                yield cost, dmg, arm


def solve(data: str) -> int:
    boss_hp, boss_dmg, boss_armor = parse_boss(data)
    return min(
        cost
        for cost, dmg, arm in all_loadouts()
        if player_wins(100, dmg, arm, boss_hp, boss_dmg, boss_armor)
    )


if __name__ == "__main__":
    assert player_wins(8, 5, 5, 12, 7, 2) is True
    assert player_wins(7, 5, 5, 12, 7, 2) is True
    assert player_wins(6, 5, 5, 12, 7, 2) is False
    data = get_data(day=21, year=2015)
    print(solve(data))
