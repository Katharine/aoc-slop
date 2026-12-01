# Advent of Code 2023 - Day 6: Wait For It

## Problem Overview

In each toy boat race of total duration $T$ milliseconds with record distance $D$ millimeters, holding the button for $h$ milliseconds ($0 \le h \le T$) gives the boat a speed of $h$ mm/ms for the remaining $T - h$ milliseconds, traveling a total distance of:

$$h(T - h)$$

We need to count the number of integer hold times $h$ that strictly beat the record:

$$h(T - h) > D \iff h^2 - Th + D < 0$$

## Approach

Using the quadratic formula, the roots are $\frac{T \pm \sqrt{T^2 - 4D}}{2}$. To avoid floating-point precision issues for large inputs, both parts compute the exact integer square root $s = \lfloor\sqrt{T^2 - 4D}\rfloor$ with `math.isqrt`, start at $h_{\text{lo}} = \lfloor(T - s) / 2\rfloor$, and adjust $h_{\text{lo}}$ by at most $\pm 1$ until:

$$h_{\text{lo}}(T - h_{\text{lo}}) > D \quad \text{and} \quad (h_{\text{lo}} - 1)(T - h_{\text{lo}} + 1) \le D$$

By symmetry of $h(T - h)$ around $T / 2$, the largest winning hold time is $h_{\text{hi}} = T - h_{\text{lo}}$, giving $T - 2h_{\text{lo}} + 1$ winning hold times in $O(1)$ time per race.

- **Part 1 (`part1.py`)**: Parse each column as a separate `(time, distance)` race and return the product of winning way counts across all races. Answer: `503424`.
- **Part 2 (`part2.py`)**: Concatenate the digits on each line (ignoring spaces) into a single race and compute its winning way count using the same $O(1)$ integer quadratic solver. Answer: `32607562`.

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2023/6/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2023/6/part2.py
```
