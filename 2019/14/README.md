# 2019 Day 14: Space Stoichiometry

## Part 1

Every chemical except `ORE` is produced by a single unique reaction, and the dependency graph from `FUEL` down to `ORE` is a DAG.

To find the minimum `ORE` required for `1 FUEL`:
1. Parse each reaction into `output_chemical -> (output_qty, [(input_qty, input_chemical), ...])`.
2. Perform a topological sort (Kahn's algorithm) starting from chemicals with zero consumers (`FUEL`) down toward `ORE`.
3. Propagate total required amounts along the topological order: once all consumers of a chemical `C` have been processed, its total demand `needed[C]` is final. Run its producing reaction `ceil(needed[C] / output_qty)` times and add `batches * input_qty` to each input chemical's demand.
4. The resulting `needed["ORE"]` is the exact minimum `ORE` needed (`178154`).

- Solution: [`part1.py`](part1.py)

## Part 2

Given `1,000,000,000,000` (1 trillion) units of `ORE`, we want the maximum `FUEL` that can be produced.

Since `ore_for_fuel(k)` (reusing the same topological propagation with `needed["FUEL"] = k`) is monotonically non-decreasing in `k`, we can:
1. Precompute the topological order once.
2. Exponentially search to bracket the upper bound `hi` where `ore_for_fuel(hi) > 10^12`.
3. Binary search between `lo` and `hi` to find the largest `k` with `ore_for_fuel(k) <= 10^12` (`6226152`).

- Solution: [`part2.py`](part2.py)
