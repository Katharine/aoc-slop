# 2025 Day 12: Christmas Tree Farm

## Part 1

We are given 6 polyomino present shapes (each fitting inside a $3 \times 3$ bounding box) and 1,000 rectangular regions (`WxH`) with required quantities of each shape. Presents can be rotated and flipped, cannot overlap on `#` cells, and must lie strictly inside the region. We need to count how many regions can fit all of their required presents.

### Key Insight

Although 2D polyomino packing is NP-hard in general, two simple O(1) bounds completely decide every region in the puzzle input:

1. **Necessary area bound (impossible)**: If the sum of `#` cells across all required presents exceeds the region's area $W \times H$, no packing can exist.
2. **Sufficient $3 \times 3$ tiling bound (trivially possible)**: Since every shape fits within a $3 \times 3$ bounding box, if the total number of presents is at most $\lfloor W / 3 \rfloor \times \lfloor H / 3 \rfloor$, we can place each present inside its own disjoint $3 \times 3$ tile with no interlocking required.

In the actual puzzle input of 1,000 regions:
- 503 regions fail the area bound (provably impossible).
- 497 regions satisfy the $3 \times 3$ tiling bound (provably possible).
- 0 regions fall in the ambiguous middle ground.

For completeness—and to solve tight cases like the problem statement's examples (`4x4` and `12x5`)—[`part1.py`](part1.py) also includes a general exact bitmask backtracking solver over all unique rotations/reflections (with symmetry breaking for identical pieces) as a fallback when neither quick bound decides a region.

- **Answer**: `497`

## Part 2

Day 12 is the final day of Advent of Code 2025 (24 stars total). With all 23 prior stars collected, solving Part 1 unlocks and awards the 24th star (`done`) to finish decorating the Christmas trees.
