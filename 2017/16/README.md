# Advent of Code 2017 - Day 16: Permutation Promenade

## Overview

Sixteen programs (`a` through `p`) start in alphabetical order and perform a sequence of three types of dance moves:

- **Spin (`sX`)**: Rotate the last `X` programs to the front.
- **Exchange (`xA/B`)**: Swap the programs at positions `A` and `B`.
- **Partner (`pA/B`)**: Swap the programs named `A` and `B`.

## Part 1 (`part1.py`)

Simulate a single pass of all moves on `list("abcdefghijklmnop")`:

- `sX` slices and concatenates the list (`progs[-x:] + progs[:-x]`).
- `xA/B` swaps elements by index.
- `pA/B` looks up the indices of the two program names and swaps them.

**Answer**: `kgdchlfniambejop`

## Part 2 (`part2.py`)

We need the program order after repeating the entire dance `1,000,000,000` times.

Two complementary approaches are implemented and cross-checked:

1. **Algebraic Decomposition (`dance_many_algebraic`)**: Position-based moves (`s`, `x`) and name-based moves (`p`) commute. Representing a state as a bijection $f: \text{pos} \to \text{name}$, one dance acts as $f \mapsto \sigma \circ f \circ \pi$, where $\pi$ is the net position permutation of all `s`/`x` moves and $\sigma$ is the net label permutation of all `p` moves. Repeating $N$ times from the identity gives $\sigma^N \circ \pi^N$, which is computed in $O(16 \log N)$ via binary exponentiation.
2. **Cycle Detection (`dance_many_cycle`)**: Because the dance is a bijection on a finite state space, simulating dances until a state repeats finds the cycle length $C$ and directly looks up index `1_000_000_000 % C`.

Both methods agree and return the final order instantaneously.

**Answer**: `fjpmholcibdgeakn`
