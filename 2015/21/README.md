# 2015 Day 21: RPG Simulator 20XX

## Problem Summary

You fight a boss in a turn-based RPG starting at 100 HP (0 base damage and armor), always attacking first. Each attack deals `max(1, attacker_damage - defender_armor)` damage, and the first combatant at or below 0 HP loses. Before the fight, you buy equipment from a fixed item shop:

- Exactly 1 weapon (5 choices)
- 0 or 1 armor (6 choices including none)
- 0, 1, or 2 distinct rings (1 + 6 + 15 = 22 choices)

This yields only `5 × 6 × 22 = 660` possible equipment loadouts.

## Approach

Instead of simulating combat turn by turn, we compute the number of turns each side needs to defeat the other directly:

- `turns_to_kill_boss = ceil(boss_hp / max(1, player_dmg - boss_armor))`
- `turns_to_kill_player = ceil(player_hp / max(1, boss_dmg - player_armor))`

Because the player attacks first, the player wins if and only if `turns_to_kill_boss <= turns_to_kill_player`.

- **Part 1** ([part1.py](part1.py)): Enumerate all 660 valid equipment loadouts and take the minimum gold cost among those where the player wins (`121`).
- **Part 2** ([part2.py](part2.py)): Reuse the same enumeration and combat check, taking the maximum gold cost among loadouts where the player loses (`201`).
