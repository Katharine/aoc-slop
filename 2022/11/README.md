# 2022 Day 11: Monkey in the Middle

## Overview

Monkeys pass items around in turns over a series of rounds. Each monkey inspects every item in its queue in order, updates the item's worry level using an arithmetic operation (`+` or `*` by a constant or `old`), checks divisibility by a monkey-specific divisor, and throws the item to one of two target monkeys. The goal is to compute the **monkey business**—the product of the inspection counts of the two most active monkeys.

## Part 1

- **Solution**: [`part1.py`](./part1.py)
- **Answer**: `90882`

We parse each monkey's starting items, operation, divisibility test, and target monkeys, then directly simulate 20 rounds. After each inspection, integer floor division (`// 3`) reduces the worry level before testing divisibility and appending the item to the recipient monkey's queue. After 20 rounds, we sort the inspection counts descending and multiply the top two.

## Part 2

- **Solution**: [`part2.py`](./part2.py)
- **Answer**: `30893109657`

Worry levels are no longer divided by 3, and we must simulate 10,000 rounds. Without reduction, worry levels grow exponentially (especially with `old * old`), making direct arbitrary-precision arithmetic infeasible.

Because every monkey's operation consists solely of addition and multiplication, and every test only checks divisibility by a monkey's divisor $d_i$, we can work modulo $M = \operatorname{lcm}(d_0, d_1, \dots, d_{n-1})$. Reducing each worry level by `% M` after every operation preserves the exact remainder modulo every divisor $d_i$, keeping all values small while yielding identical throw trajectories across all 10,000 rounds.
