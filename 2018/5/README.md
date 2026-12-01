# Advent of Code 2018 - Day 5: Alchemical Reduction

## Overview

Given a polymer represented as a string of ASCII letters where uppercase and lowercase of the same letter represent opposite polarities of the same unit type, adjacent units of the same type and opposite polarity destroy each other in chain reactions.

## Part 1 (`part1.py`)

We simulate the full polymer reduction in $O(n)$ time and $O(n)$ space using a stack:

- Iterate through each unit in the polymer.
- If the stack is non-empty and its top element is the same letter with opposite case (`stack[-1] != ch and stack[-1].lower() == ch.lower()`), pop the top element (both units annihilate).
- Otherwise, push the unit onto the stack.

The remaining length of the stack after a single pass is the answer (**`11242`**).

## Part 2 (`part2.py`)

We want to remove all units of one type (both polarities) so that the fully reacted remaining polymer is as short as possible.

Because polymer reduction is word reduction in the free group (where `a` and `A` are inverses) and deleting a generator and its inverse is a group homomorphism, pre-reacting the polymer once before testing each unit type yields the exact same result while shrinking the input from 50,000 units to 11,242 units.

For each distinct unit type remaining in the reduced polymer, we re-run the stack reduction skipping both cases of that letter and take the minimum resulting length (**`5492`**).
