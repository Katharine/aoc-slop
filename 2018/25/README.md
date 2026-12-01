# Advent of Code 2018 — Day 25: Four-Dimensional Adventure

## Part 1

We are given a list of 4D integer coordinates `(x, y, z, w)` representing fixed points in spacetime. Two points belong to the same constellation if their 4D Manhattan distance is at most `3`, or if they are connected via a chain of points where each consecutive pair is within Manhattan distance `3`.

This is a connected-components problem on an undirected graph where vertices are the points and edges connect any pair `(p, q)` with:

```
|x1 - x2| + |y1 - y2| + |z1 - z2| + |w1 - w2| <= 3
```

In [`part1.py`](part1.py), we use a Disjoint Set Union (Union-Find) data structure with path compression and union by rank. For all `O(N^2)` pairs of points (`N = 1245`), we union their sets whenever their 4D Manhattan distance is `<= 3`, and finally count the number of distinct roots.

- **Answer:** `367`

## Part 2

As the final puzzle of Advent of Code 2018, Part 2 requires all 49 prior stars to trigger the chronal underflow and claim the 50th star. With all 49 stars collected upon solving Part 1, the 50th star was claimed automatically via `aocd` (`"done"`), completing Advent of Code 2018 (`50*`).
