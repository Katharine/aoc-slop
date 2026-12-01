# Advent of Code 2020 - Day 11: Seating System

## Problem Summary

Simulate a 2D cellular automaton on a ferry waiting area grid containing floor (`.`), empty seats (`L`), and occupied seats (`#`). Floor cells never change, and all seats update simultaneously until the layout reaches a fixed point.

## Approach

Because seat positions are fixed and floor cells never change, both parts can be modeled as a static graph over only the seat cells:

- **Precomputation**: Index every seat (`L` or `#`) from `0` to `N - 1` and build an adjacency list `neighbors[i]` once before simulating.
  - **Part 1 (`part1.py`)**: Each seat connects to existing seats in the 8 immediately adjacent cells. An empty seat becomes occupied if `0` neighbors are occupied; an occupied seat becomes empty if `>= 4` neighbors are occupied.
  - **Part 2 (`part2.py`)**: Each seat casts a ray in each of the 8 directions, skipping floor cells (`.`) and connecting to the **first** seat encountered in that direction (if any). An empty seat becomes occupied if `0` visible seats are occupied; an occupied seat becomes empty if `>= 5` visible seats are occupied.
- **Simulation**: Repeatedly compute the next state array synchronously from the current state array until a round produces no changes, then sum the occupied seats.

## Answers

- **Part 1**: `2368`
- **Part 2**: `2124`
