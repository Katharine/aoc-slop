# Advent of Code 2021 - Day 9: Smoke Basin

## Part 1

Given a 2D heightmap of single digits (`0`–`9`), we find all **low points**—cells strictly lower than all of their orthogonally adjacent neighbors (up, down, left, right). Each low point contributes a risk level of `height + 1`, and the answer is the sum of all risk levels.

- **Implementation**: [`part1.py`](part1.py) iterates over every cell `(r, c)` in the grid, checks whether its value is strictly less than every in-bounds orthogonal neighbor, and accumulates `val + 1`.
- **Complexity**: $O(R \cdot C)$ time and space for an $R \times C$ grid.
- **Answer**: `498`

## Part 2

Each low point defines a **basin** of all cells that flow downward to it, with cells of height `9` acting as walls that belong to no basin and every other cell belonging to exactly one basin. Because `9`s partition the heightmap into basins, each basin corresponds to a 4-connected component of cells with height `< 9`.

- **Implementation**: [`part2.py`](part2.py) runs a breadth-first search (BFS) flood fill from every unvisited cell with height `< 9` to compute each connected component's size (while asserting each component contains exactly one low point), sorts the basin sizes in descending order, and multiplies the three largest sizes.
- **Complexity**: $O(R \cdot C)$ time for BFS traversal (plus $O(B \log B)$ to sort the $B$ basin sizes) and $O(R \cdot C)$ space.
- **Answer**: `1071000`
