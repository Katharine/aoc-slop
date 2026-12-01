# Advent of Code 2016 - Day 13: A Maze of Twisty Little Cubicles

## Overview

Each coordinate $(x, y)$ with $x \ge 0$ and $y \ge 0$ is classified as either an open space or a wall by evaluating:

$$v(x, y) = x^2 + 3x + 2xy + y + y^2 + \text{favorite}$$

and counting the number of `1` bits in the binary representation of $v(x, y)$ (`int.bit_count()`). An even bit count indicates an open space; an odd bit count indicates a wall. Movement is allowed only in the four orthogonal directions within the non-negative quadrant, starting from $(1, 1)$.

## Part 1

Find the fewest number of steps from $(1, 1)$ to $(31, 39)$.

Since every step has uniform cost 1, a standard Breadth-First Search (BFS) from $(1, 1)$ tracking visited coordinates finds the shortest path as soon as $(31, 39)$ is popped from the queue.

- **Answer:** `90` (`part1.py`)

## Part 2

Count how many distinct coordinates (including the starting location $(1, 1)$) are reachable in at most `50` steps.

Using the same BFS from $(1, 1)$, we stop expanding nodes once their distance reaches `50` and return the total number of visited coordinates.

- **Answer:** `135` (`part2.py`)
