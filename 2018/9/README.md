# Advent of Code 2018 - Day 9: Marble Mania

## Problem Summary

Elves take turns placing numbered marbles (`0` through `last_marble`) into a circle:

- For normal turns (`marble % 23 != 0`), the marble is inserted between the marbles 1 and 2 positions clockwise of the current marble, becoming the new current marble.
- When `marble % 23 == 0`, the current player keeps that marble (adding its value to their score), removes the marble 7 positions counter-clockwise from the current marble (adding its value to their score as well), and sets the marble immediately clockwise of the removed marble as the new current marble.

## Approach

Representing the circle with Python's `collections.deque` keeps the current marble at the right end (`index -1`), with clockwise movement to the right:

- **Normal turn**: `circle.rotate(-1)` advances 1 step clockwise so the next `circle.append(marble)` inserts between 1 and 2 steps clockwise and leaves the new marble at the right end as the current marble.
- **Multiple of 23**: `circle.rotate(7)` moves the marble 7 steps counter-clockwise to the right end; `circle.pop()` removes and scores it; `circle.rotate(-1)` moves the marble immediately clockwise of it (now at index `0`) to the right end as the new current marble.

Each turn takes $O(1)$ time, giving $O(M)$ total time and $O(M)$ space where $M$ is the last marble number.

## Parts

- **Part 1** (`part1.py`): Simulates the game up to `last_marble` (`71082` marbles with `413` players) and returns the maximum score (`416424`).
- **Part 2** (`part2.py`): Uses the same $O(M)$ `deque` simulation with `last_marble * 100` (`7,108,200` marbles), completing in roughly a second and returning `3498287922`.
