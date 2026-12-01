# 2018 Day 20: A Regular Map

## Approach

The puzzle input is a regular expression describing all routes through a grid of rooms and doors starting from `(0, 0)`.

### Building the Room Graph & Distances (`part1.py`)

We parse the regex in a single linear pass while maintaining the set of all currently reachable room coordinates (`current`) and a stack for nested parenthesized branch groups `(starts, ends)`:

- **`N`, `S`, `E`, `W`**: Step from every position in `current` in the given direction, recording undirected door edges in an adjacency map and updating `current` to the resulting positions.
- **`(`**: Push `(current, set())` onto the stack to remember the group's starting positions and accumulate branch endpoints.
- **`|`**: Merge `current` into the top group's `ends` set and reset `current` to a copy of the group's `starts` set.
- **`)`**: Pop `(starts, ends)`, merge `current` into `ends`, and set `current = ends`.

Tracking a set of active positions handles arbitrary branching (including non-looping branches followed by additional steps, empty options like `(NEWS|)`, and arbitrarily nested groups) exactly.

Once every door in the facility has been added to the undirected adjacency graph, a single breadth-first search (BFS) from `(0, 0)` computes the shortest-path door count to every reachable room.

### Part 1

Return the maximum shortest-path distance across all rooms: `max(dist.values())`.

- **Answer**: `4180`

### Part 2 (`part2.py`)

Reuse `build_distances` from `part1.py` and count how many rooms have a shortest path passing through at least `1000` doors: `sum(1 for d in dist.values() if d >= 1000)`.

- **Answer**: `8321`
