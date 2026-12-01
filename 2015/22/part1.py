import heapq
import re
from aocd import get_data

SPELLS = [
    # (name, cost, damage, heal, shield, poison, recharge)
    ("Magic Missile", 53, 4, 0, 0, 0, 0),
    ("Drain", 73, 2, 2, 0, 0, 0),
    ("Shield", 113, 0, 0, 6, 0, 0),
    ("Poison", 173, 0, 0, 0, 6, 0),
    ("Recharge", 229, 0, 0, 0, 0, 5),
]


def parse_input(data: str) -> tuple[int, int]:
    hp = int(re.search(r"Hit Points:\s*(\d+)", data).group(1))
    damage = int(re.search(r"Damage:\s*(\d+)", data).group(1))
    return hp, damage


def min_mana_to_win(
    player_hp: int,
    player_mana: int,
    boss_hp: int,
    boss_damage: int,
    hard_mode: bool = False,
) -> int:
    start = (player_hp, player_mana, boss_hp, 0, 0, 0)
    # Priority queue entries: (mana_spent, is_ongoing, state)
    # is_ongoing = 0 for win, 1 for ongoing state
    pq: list[tuple[int, int, tuple[int, ...]]] = [(0, 1, start)]
    best: dict[tuple[int, int, int, int, int, int], int] = {start: 0}

    while pq:
        spent, is_ongoing, state = heapq.heappop(pq)
        if is_ongoing == 0:
            return spent
        if spent > best.get(state, 10**18):
            continue

        p_hp, mana, b_hp, shield, poison, recharge = state

        # Start of player turn
        if hard_mode:
            p_hp -= 1
            if p_hp <= 0:
                continue

        if shield > 0:
            shield -= 1
        if poison > 0:
            b_hp -= 3
            poison -= 1
        if recharge > 0:
            mana += 101
            recharge -= 1

        if b_hp <= 0:
            return spent

        for _, cost, dmg, heal, s_dur, p_dur, r_dur in SPELLS:
            if mana < cost:
                continue
            if s_dur and shield > 0:
                continue
            if p_dur and poison > 0:
                continue
            if r_dur and recharge > 0:
                continue

            n_spent = spent + cost
            n_mana = mana - cost
            n_p_hp = p_hp + heal
            n_b_hp = b_hp - dmg
            n_shield = s_dur if s_dur else shield
            n_poison = p_dur if p_dur else poison
            n_recharge = r_dur if r_dur else recharge

            if n_b_hp <= 0:
                heapq.heappush(pq, (n_spent, 0, ()))
                continue

            # Boss turn
            armor = 7 if n_shield > 0 else 0
            if n_shield > 0:
                n_shield -= 1
            if n_poison > 0:
                n_b_hp -= 3
                n_poison -= 1
            if n_recharge > 0:
                n_mana += 101
                n_recharge -= 1

            if n_b_hp <= 0:
                heapq.heappush(pq, (n_spent, 0, ()))
                continue

            n_p_hp -= max(1, boss_damage - armor)
            if n_p_hp <= 0:
                continue

            nxt = (n_p_hp, n_mana, n_b_hp, n_shield, n_poison, n_recharge)
            if n_spent < best.get(nxt, 10**18):
                best[nxt] = n_spent
                heapq.heappush(pq, (n_spent, 1, nxt))

    raise ValueError("No winning strategy found")


def solve(data: str) -> int:
    boss_hp, boss_damage = parse_input(data)
    return min_mana_to_win(50, 500, boss_hp, boss_damage, hard_mode=False)


if __name__ == "__main__":
    assert min_mana_to_win(10, 250, 13, 8) == 226
    assert min_mana_to_win(10, 250, 14, 8) == 641
    data = get_data(day=22, year=2015)
    print(solve(data))
