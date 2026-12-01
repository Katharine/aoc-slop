# Advent of Code 2022 - Day 2: Rock Paper Scissors

## Problem Summary

We are given a strategy guide of Rock Paper Scissors rounds, where each line contains two letters:
- The first column represents the opponent's move: `A` (Rock), `B` (Paper), `C` (Scissors).
- Each round's score is the sum of the selected shape score (Rock = 1, Paper = 2, Scissors = 3) and the round outcome score (Loss = 0, Draw = 3, Win = 6).

Representing the shapes cyclically modulo 3 as `Rock = 0`, `Paper = 1`, and `Scissors = 2` makes the win/loss/draw relationships simple modular arithmetic: shape `(s + 1) % 3` beats `s`, and `(s - 1) % 3` loses to `s`.

## Part 1 (`part1.py`)

In Part 1, the second column (`X`, `Y`, `Z`) is interpreted directly as our chosen shape (`Rock`, `Paper`, `Scissors`).

For each round with opponent shape `opp` and our shape `me`:
- `shape_score = me + 1`
- `diff = (me - opp) % 3` gives the outcome: `0` is a draw (`3`), `1` is a win (`6`), and `2` is a loss (`0`).

Summing across all rounds produces **`10941`**.

## Part 2 (`part2.py`)

In Part 2, the second column specifies the desired outcome:
- `X`: lose (`delta = -1`, `outcome_score = 0`)
- `Y`: draw (`delta = 0`, `outcome_score = 3`)
- `Z`: win (`delta = +1`, `outcome_score = 6`)

For each round, we compute the required shape `me = (opp + delta) % 3`, add its shape score `me + 1` plus `outcome_score`, and sum across all rounds to get **`13071`**.
