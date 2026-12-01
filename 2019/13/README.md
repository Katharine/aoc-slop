# Advent of Code 2019 Day 13: Care Package

## Part 1

The puzzle input is an Intcode program simulating an arcade Breakout game. Every three output values encode `(x, y, tile_id)`, where `tile_id == 2` represents a breakable block tile.

In `part1.py`, we run the full Intcode computer (supporting position, immediate, and relative parameter modes and unbounded zero-initialized memory) until it halts, record the final tile at each `(x, y)` coordinate, and count how many tiles have `tile_id == 2`.

- **Answer**: `296`

## Part 2

Setting memory address `0` to `2` starts the game in free-play mode. Output triples with `x == -1, y == 0` update the segment display score rather than drawing a tile, and input instructions (`opcode 3`) read the joystick position (`-1` left, `0` neutral, `1` right).

In `part2.py`, we pause the Intcode computer whenever it awaits joystick input, process all emitted `(x, y, val)` triples to track the current score, screen state, horizontal paddle position (`tile_id == 3`), and ball position (`tile_id == 4`), and supply `sign(ball_x - paddle_x)` as the next joystick input so the paddle continuously tracks the ball until all blocks are cleared and the program halts.

- **Answer**: `13824`
