# Advent of Code 2019 — Day 22: Slam Shuffle

## Approach

Each of the three shuffling techniques transforms a card's position $x$ in a deck of size $M$ by an affine map modulo $M$:

- **`deal into new stack`**: $x \mapsto (-x - 1) \bmod M$
- **`cut N`**: $x \mapsto (x - N) \bmod M$
- **`deal with increment N`**: $x \mapsto (N \cdot x) \bmod M$

Because the composition of affine maps modulo $M$ is itself an affine map, the entire sequence of shuffle instructions reduces to a single pair $(a, b)$ representing:

$$f(x) = (a x + b) \bmod M$$

### Part 1 ([`part1.py`](part1.py))

Compose all instructions modulo $M = 10007$ to get $(a, b)$, then evaluate $(a \cdot 2019 + b) \bmod 10007$ directly (cross-checked against a full deck simulation).

- **Answer**: `2480`

### Part 2 ([`part2.py`](part2.py))

With $M = 119315717514047$ cards and $K = 101741582076661$ repeated shuffles:

1. Compose one full shuffle into $f(x) = (a x + b) \bmod M$.
2. Compute the $K$-fold composition $f^K(x) = (A x + B) \bmod M$ in $O(\log K)$ time using binary exponentiation of affine transformations (equivalently, $A = a^K \bmod M$ and $B = b \cdot (a^K - 1) \cdot (a - 1)^{-1} \bmod M$).
3. Invert $f^K$ to find which starting card $c$ lands in position $y = 2020$:
   $$c = (y - B) \cdot A^{-1} \bmod M$$

- **Answer**: `62416301438548`
