# Advent of Code 2020 - Day 9: Encoding Error

## Part 1

Given a stream of numbers starting with a 25-number preamble, each subsequent number must be the sum of two distinct-valued numbers among the immediately preceding 25 numbers.

In `part1.py`, we iterate from index `25` onward, place the preceding 25 values in a set `window`, and check whether there exists `x in window` such that `target - x != x` and `target - x in window`. The first number failing this check is the answer: **`105950735`**.

## Part 2

Using the invalid number from Part 1 as `target`, we need a contiguous subarray of length at least 2 summing to `target`, and then return `min(subarray) + max(subarray)`.

In `part2.py`, we compute running prefix sums in O(n) time while storing the earliest index of each prefix sum in a dictionary `seen`. Whenever `prefix - target` exists in `seen` at an index at least 2 positions earlier, the corresponding contiguous slice sums to `target`. Adding its minimum and maximum values yields the encryption weakness: **`13826915`**.
