# 2018 Day 1: Chronal Calibration

## Part 1

Starting from a frequency of `0`, apply every signed integer frequency change in the input once and compute the final frequency. This is simply the sum of all parsed integers in the input.

- Solution: [`part1.py`](part1.py)
- Answer: `582`

## Part 2

Repeat the list of frequency changes cyclically (starting from `0`, which counts as already seen) until a frequency is reached for the second time. Using `itertools.cycle` over the parsed changes and tracking visited frequencies in a `set` initialized with `{0}` finds the first repeated frequency directly.

- Solution: [`part2.py`](part2.py)
- Answer: `488`
