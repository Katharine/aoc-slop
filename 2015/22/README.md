# Advent of Code 2015 - Day 22: Wizard Simulator 20XX

## Problem Summary

Simulate turn-based wizard combat against a boss (starting at 50 HP and 500 mana) where on each player turn you cast one of five spells (Magic Missile, Drain, Shield, Poison, Recharge), and active timed effects tick at the start of every turn (both player and boss turns). Find the minimum total mana spent to defeat the boss.

- **Part 1**: Normal mode.
- **Part 2**: Hard mode — at the start of each player turn (before any effects apply), the player loses 1 HP, losing immediately if HP drops to or below 0.

## Approach

Both parts are modeled as shortest-path search over the combat state space using **Dijkstra's algorithm**, ordered by cumulative mana spent:

- **State**: `(player_hp, mana, boss_hp, shield_timer, poison_timer, recharge_timer)` at the start of each player turn.
- **Transitions**:
  1. *(Part 2 only)* Subtract 1 from `player_hp`; prune if `player_hp <= 0`.
  2. Apply active start-of-turn effects (Shield, Poison, Recharge) and decrement their timers. If `boss_hp <= 0`, the fight is won at the current mana cost.
  3. Branch on each affordable spell whose effect timer is currently `0`, deducting mana and applying its instant damage/heal or setting its effect timer.
  4. If the boss survives, simulate the deterministic boss turn immediately: apply active effects (computing armor from Shield before decrementing its timer), check for boss defeat, otherwise apply `max(1, boss_damage - armor)` damage to the player.
  5. Push terminal wins `(mana_spent, 0, ())` and surviving next states `(mana_spent, 1, next_state)` into the min-heap, tracking the best known mana spent per state.

Because every spell has a positive mana cost, the first winning entry popped from the priority queue is guaranteed to be the global minimum mana spent.

## Results

- **Part 1**: `1824` (`part1.py`)
- **Part 2**: `1937` (`part2.py`)
