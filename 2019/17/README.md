# 2019 Day 17: Set and Forget

## Part 1

Run the puzzle input on a full Intcode computer (supporting position, immediate, and relative parameter modes plus expandable zero-initialized memory) and decode the integer outputs as ASCII characters to render the scaffolding grid.

A scaffold intersection is any grid cell `(x, y)` where the cell itself and all four orthogonal neighbors (up, down, left, right) are scaffold tiles (`#`, `^`, `v`, `<`, or `>`). Its alignment parameter is `x * y`. Summing `x * y` over all intersections gives **`2080`**.

Solution: [`part1.py`](part1.py)

## Part 2

To guide the vacuum robot across every scaffold tile:

1. **Path tracing**: Starting from the robot's initial position and heading on the Part 1 grid, greedily move straight through intersections and turn `L` or `R` only when unable to continue straight, stopping when neither turn leads to a scaffold tile. Verifying the visited set confirms this covers every scaffold cell.
2. **Routine compression**: Use backtracking over the sequence of movement tokens to decompose the full path into a main routine (`A`/`B`/`C`) and three movement functions (`A`, `B`, `C`), each with an ASCII representation of at most 20 characters.
   - Main: `A,B,B,A,C,A,C,A,C,B`
   - `A`: `L,6,R,12,R,8`
   - `B`: `R,8,R,12,L,12`
   - `C`: `R,12,L,12,L,4,L,4`
3. **Execution**: Set address `0` of the Intcode program to `2`, feed the newline-terminated ASCII inputs (with `n` for continuous video feed), and read the final non-ASCII output value for the collected space dust: **`742673`**.

Solution: [`part2.py`](part2.py)
