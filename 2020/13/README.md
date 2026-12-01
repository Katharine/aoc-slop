# Advent of Code 2020 - Day 13: Shuttle Search

## Part 1 (`part1.py`)

Given an earliest departure timestamp $T$ and a list of active bus IDs (ignoring `x`), each bus with ID $b$ departs at every multiple of $b$. The wait time after timestamp $T$ for bus $b$ is:

$$\text{wait}(b) = (-T) \bmod b$$

We find the bus $b$ that minimizes $\text{wait}(b)$ and return $b \times \text{wait}(b)$.

- **Answer**: `4722`

## Part 2 (`part2.py`)

We need the earliest non-negative timestamp $t$ such that every active bus $b_i$ at index $i$ in the schedule departs at $t + i$:

$$t + i \equiv 0 \pmod{b_i} \iff t \equiv -i \pmod{b_i}$$

This is a system of modular congruences solved via the Chinese Remainder Theorem. Starting from $t = 0$ and modulus $\text{step} = 1$, we merge each constraint $(i, b_i)$ iteratively using `math.gcd` and modular inverses (`pow(..., -1, ...)`), updating $(t, \text{step})$ to the unique solution modulo $\operatorname{lcm}(\text{step}, b_i)$.

- **Answer**: `825305207525452`
