# Advent of Code 2015 - Day 12: JSAbacusFramework.io

## Problem Summary

We are given a JSON document containing nested arrays, objects, strings, and numbers.

- **Part 1**: Find the sum of all numbers in the JSON document.
- **Part 2**: Find the sum of all numbers while ignoring any JSON object (and all of its descendants) that has any property with the value `"red"`. Arrays containing `"red"` are not affected.

## Solution Approach

Both parts parse the input using Python's `json.loads` and recursively traverse the parsed structure:

- **`part1.py`**: Recursively sums every `int` (excluding `bool`), recursing into `list` elements and `dict` values.
  - Answer: `156366`
- **`part2.py`**: Uses the same recursive traversal, adding a single check for `dict` nodes: if `"red" in obj.values()`, return `0` immediately to skip the object and all of its children.
  - Answer: `96852`

Both traversals run in $O(N)$ time where $N$ is the size of the JSON document.
