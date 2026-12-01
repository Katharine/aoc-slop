# Advent of Code 2024 - Day 2: Red-Nosed Reports

## Problem Summary

Each line of the input is a report consisting of space-separated integer levels.

## Part 1 (`part1.py`)

A report is **safe** if:
1. All adjacent differences `b - a` have the same sign (strictly increasing or strictly decreasing).
2. Every adjacent difference has magnitude between `1` and `3` inclusive.

Equivalently, either every adjacent difference satisfies `1 <= d <= 3`, or every adjacent difference satisfies `-3 <= d <= -1`. We count all reports meeting this criterion.

**Answer:** `369`

## Part 2 (`part2.py`)

With the **Problem Dampener**, a report is also considered safe if removing any single level produces a safe report under the Part 1 rules.

Because each report is short, we check whether the report is already safe or whether removing the level at any index `i` (`levels[:i] + levels[i + 1:]`) yields a safe report.

**Answer:** `428`
