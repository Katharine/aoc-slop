# 2021 Day 20: Trench Map

## Problem Summary

We are given a 512-character image enhancement algorithm and a finite 2D input image of light (`#`) and dark (`.`) pixels embedded in an infinite grid of initially dark pixels. At each enhancement step, every pixel's new value is determined simultaneously by taking the 3×3 neighborhood centered on that pixel, reading the 9 pixels row-by-row as a 9-bit binary number (`.` = 0, `#` = 1), and indexing into the 512-character algorithm string.

- **Part 1**: Count the number of lit pixels after **2** enhancement steps.
- **Part 2**: Count the number of lit pixels after **50** enhancement steps.

## Approach

### Tracking the Infinite Background

Although the example input has `algo[0] == '.'` (keeping the infinite exterior permanently dark), the actual puzzle input has `algo[0] == '#'` and `algo[511] == '.'`. This means every pixel far outside the active region flips from dark (`0`) to light (`1`) on odd steps and back from light (`1`) to dark (`0`) on even steps.

To handle the infinite grid exactly:
1. Maintain the active region as a bounded NumPy array `grid` along with a single scalar `bg` (`0` or `1`) representing the uniform state of all infinitely many pixels outside `grid`.
2. At each step, the active region can grow by at most 1 pixel in each direction (from `(H, W)` to `(H + 2, W + 2)`). Any pixel farther out sees a 3×3 block of all `bg` pixels.
3. Pad `grid` by 2 cells on every side with `bg`, compute the 9-bit index for every cell in the `(H + 2, W + 2)` output region via vectorized bit-shifts over the 9 shifted slices of the padded array, and look up the new pixels via `algo[idx]`.
4. Update the exterior state: `bg = algo[511 if bg else 0]`.

### Complexity

Starting from an $N \times N$ grid ($N = 100$), after $S$ steps the grid size is $(N + 2S) \times (N + 2S)$. With vectorized NumPy slicing, total work is $O(S (N + S)^2)$, running in milliseconds for both $S = 2$ and $S = 50$.

## Results

- **Part 1** (`part1.py`): `5057`
- **Part 2** (`part2.py`): `18502`
