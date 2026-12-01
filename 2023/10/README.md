# Advent of Code 2023 - Day 10: Pipe Maze

## Part 1

Find the single main loop starting at `S` and determine the distance along the loop to the farthest tile from `S`.

- Each pipe symbol (`|`, `-`, `L`, `J`, `7`, `F`) maps to its two cardinal connection directions.
- From `S`, identify the two neighboring tiles whose pipe shapes connect back to `S`.
- Run a breadth-first search (BFS) from `S` along connected loop pipes to record the shortest loop distance to every tile in the main loop.
- The maximum recorded distance (half the loop length) is **6842**.

## Part 2

Count the number of tiles strictly enclosed by the main loop (including non-loop junk pipes, while allowing paths to squeeze between parallel pipes).

- Walk the main loop in order to form a simple lattice polygon of $B$ boundary vertices (one unit step per tile).
- Compute twice the polygon's area $2A$ via the **Shoelace formula**, then apply **Pick's theorem** ($A = I + B/2 - 1$):
  $$I = \frac{2A - B}{2} + 1$$
- Cross-checked against **even-odd ray casting** across each row (replacing `S` with its inferred pipe type and toggling parity on main-loop pipes connecting north: `|`, `L`, `J`).
- Both methods yield **393** enclosed tiles.
