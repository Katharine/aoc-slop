# 2026 Day 12: Unfathomable Workshop

## Problem Summary

We are given 36 room types, each with a `19x19` recursive room-name template and a `19x19` mundane `#`/`.` grid. Every mundane room has a single doorway on each of its four outer walls, always at the midpoint (index `9`).

Starting with room `T` deployed in recursive mode, we perform 8 recursive expansions (producing a $19^9 \times 19^9$ grid of rooms) and then deploy each room in mundane mode (a $19^{10} \times 19^{10}$ map of walls and floors).

- **Part 1**: Find the shortest 4-directional path (in steps) from any empty space in the leftmost column to any empty space in the rightmost column.
- **Part 2**: Final day completion star—automatically awarded upon collecting all 23 prior stars and completing Part 1 (`Both parts of this puzzle are complete! They provide two gold stars: **`, `24*` total).

## Solution (`part1.py`)

Directly expanding the $19^{10} \times 19^{10}$ grid is infeasible, so we exploit the hierarchical structure bottom-up:

1. **Base level (mundane rooms)**: For each room type, run BFS from each of its 4 midpoint doorways (`T`, `B`, `L`, `R`) to compute the shortest internal distances between reachable doorways.
2. **Inductive boundary property**: Checking all `76` boundary ports of a 1-level expanded block $M_1(R)$ shows that for every room type $R$, **only the 4 midpoint doorways** can reach any other boundary port of $M_1(R)$ (and their pairwise connectivity matches the mundane level). By induction, at every level $d \ge 1$, no non-midpoint boundary port can traverse through a block to another boundary port, nor can any valid full-map crossing start or end at a non-midpoint port.
3. **Bottom-up DP (levels $1 \dots 9$)**: At each expansion level, represent each room type by its $4 \times 4$ midpoint-doorway distance dictionary. For each room type $R$, run Dijkstra over its `19x19` grid of subroom midpoint doorways (with edge weights given by the previous level's distance tables inside each subroom, plus cost `1` to cross between adjacent subrooms) to obtain the next level's $4 \times 4$ midpoint distance table.
4. After 9 contractions (initial `T` template + 8 recursive expansions), the answer is `cur["T"]["L"]["R"] = 882507599436548`.
