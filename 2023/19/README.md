# 2023 Day 19: Aplenty

## Problem Summary

Each machine part has four integer ratings (`x`, `m`, `a`, `s`) and passes through a DAG of named workflows starting at `in`. Each workflow contains an ordered list of conditional rules (`<cat><op><val>:<dest>`) followed by an unconditional fallback destination, where `<dest>` is another workflow name, `A` (accept), or `R` (reject).

## Solutions

- **Part 1 ([part1.py](part1.py))**: Parses all workflows and parts, simulates each part starting from workflow `in` by applying the first matching rule in each workflow until reaching `A` or `R`, and sums `x + m + a + s` for every accepted part.
  - Answer: `342650`

- **Part 2 ([part2.py](part2.py))**: Instead of evaluating individual parts, propagates 4D hyper-rectangles of inclusive intervals (starting from `[1, 4000]` for each of `x`, `m`, `a`, `s`) through the workflows starting at `in`. Each conditional rule splits the active interval for its category into a matching sub-interval (recursed on the rule's destination) and a non-matching remainder (passed to subsequent rules). Whenever a non-empty box reaches `A`, its volume $\prod (hi - lo + 1)$ is added to the total. Because every split produces disjoint regions, accepted boxes never overlap.
  - Answer: `130303473508222`
