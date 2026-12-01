# 2021 Day 21: Dirac Dice

## Part 1

Simulate the practice game on a 10-space circular track (`1` through `10`) using a deterministic 100-sided die (`1, 2, ..., 100, 1, ...`). On each turn, the active player rolls three times, advances `(pos - 1 + move) % 10 + 1`, and adds the landing space to their score. As soon as a player reaches at least `1000`, return `losing_score * total_rolls`.

- Solution: [`part1.py`](part1.py)
- Answer: `504972`

## Part 2

With the 3-sided quantum die, each turn consists of three rolls, producing 27 universe splits grouped into just 7 distinct movement sums (`3` through `9` with multiplicities `1, 3, 6, 7, 6, 3, 1`).

Because the game state is completely determined by the current player's position and score and the waiting player's position and score `(p1, s1, p2, s2)` with `s1, s2 < 21`, there are at most `10 * 21 * 10 * 21 = 44,100` non-terminal states. Memoizing `count_wins(p1, s1, p2, s2)` with `functools.cache` computes exact win counts across all universes in milliseconds.

- Solution: [`part2.py`](part2.py)
- Answer: `446968027750017`
