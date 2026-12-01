# Advent of Code 2020 - Day 22: Crab Combat

## Overview

Two players each hold a deck of uniquely numbered cards (1 through 50) and play rounds by drawing their top cards. Once one player collects all cards (or wins via loop detection in Part 2), their score is computed as $\sum_{i=1}^{N} c_i \cdot i$, where $c_1$ is the bottom card and $c_N$ is the top card.

## Part 1 (`part1.py`)

Standard Combat is simulated directly using two `collections.deque` instances:

1. Pop the top card from each deck (`c1`, `c2`).
2. Append `(c1, c2)` to the bottom of Player 1's deck if `c1 > c2`, else append `(c2, c1)` to the bottom of Player 2's deck.
3. Repeat until one deck is empty and compute the winning deck's score.

- **Answer**: `32366`

## Part 2 (`part2.py`)

Recursive Combat adds two mechanics to each game:

1. **Infinite-loop prevention**: Each game maintains a `seen` set of prior `(bytes(d1), bytes(d2))` deck configurations (valid since all card values fit in a single byte). If a configuration repeats within the same game, Player 1 immediately wins that game.
2. **Recursive sub-games**: If both players have at least as many cards remaining as the values of the cards they just drew (`len(d1) >= c1` and `len(d2) >= c2`), the round winner is determined by playing a recursive sub-game with copies of the next `c1` and `c2` cards respectively. Otherwise, the higher card wins the round.

### Sub-game Pruning Optimization

In any sub-game (where only the winner matters, not the final card order), if Player 1 holds the highest card $M$ in the sub-game and $M > |d_1| + |d_2| - 2$, Player 1 is guaranteed to win immediately:

- Whenever Player 1 draws $M$, at most $|d_1| + |d_2| - 2$ cards remain in Player 1's deck (since Player 2 must hold at least one card), so drawing $M$ can never trigger a sub-game.
- Because $M$ beats every other card in the sub-game, Player 1 can never lose $M$ and therefore can never run out of cards—meaning the sub-game must end with either Player 2 running out of cards or a repeated state, both of which are wins for Player 1.

- **Answer**: `30891`
