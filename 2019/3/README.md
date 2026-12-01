# Advent of Code 2019 - Day 3: Crossed Wires

## Overview

Two wires start at the central port `(0, 0)` and follow comma-separated directional instructions (`R`, `L`, `U`, `D` with integer step lengths) on a 2D grid. We need to find intersections between the two wires (excluding the central port and self-intersections).

## Part 1 (`part1.py`)

Trace each wire step-by-step from `(0, 0)` and record all visited `(x, y)` grid coordinates in a set. Take the set intersection of both wires' visited coordinates (excluding `(0, 0)`) and compute the minimum Manhattan distance `|x| + |y|`.

- **Answer**: `860`

## Part 2 (`part2.py`)

Instead of a set, map each visited coordinate `(x, y)` to the step count at the **first** time that wire visits `(x, y)`. For every intersection point shared by both wires (excluding `(0, 0)`), sum the two wires' first-visit step counts and return the minimum total signal delay.

- **Answer**: `9238`
