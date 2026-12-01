# Advent of Code 2022 - Day 10: Cathode-Ray Tube

## Summary

We simulate a simple single-register (`X`, initially `1`) CPU executing `noop` (1 cycle) and `addx V` (2 cycles, updating `X += V` after the second cycle).

## Part 1

Record the value of `X` during every cycle (`noop` emits `[X]`, `addx V` emits `[X, X]` before adding `V` to `X`). The signal strength during cycle `c` is `c * X`, and we sum the signal strengths at cycles 20, 60, 100, 140, 180, and 220.

- **Solution**: [`part1.py`](part1.py)
- **Answer**: `11960`

## Part 2

Using the same cycle-by-cycle trace of `X` over 240 cycles, a 40×6 CRT draws one pixel per cycle left-to-right, top-to-bottom. On cycle `i` (0-indexed), the CRT column is `col = i % 40`. A pixel is lit (`#`) if `abs(col - X) <= 1` (the 3-pixel sprite centered at `X` overlaps `col`), and dark (`.`) otherwise.

Rendering the 6×40 CRT displays eight capital letters:

```text
####...##..##..####.###...##..#....#..#.
#.......#.#..#.#....#..#.#..#.#....#..#.
###.....#.#....###..#..#.#....#....####.
#.......#.#....#....###..#.##.#....#..#.
#....#..#.#..#.#....#....#..#.#....#..#.
####..##...##..#....#.....###.####.#..#.
```

- **Solution**: [`part2.py`](part2.py)
- **Answer**: `EJCFPGLH`
