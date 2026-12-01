# 2023 Day 20: Pulse Propagation

## Part 1

Simulate the module network over `1000` button presses using a FIFO queue (`collections.deque`):

- Each button press enqueues a `low` pulse from `button` to `broadcaster`.
- `broadcaster` forwards any incoming pulse to all its destinations.
- Flip-flop modules (`%`) ignore `high` pulses; on a `low` pulse they toggle their boolean state and broadcast the new state (`high` when turned on, `low` when turned off).
- Conjunction modules (`&`) track the most recent pulse received from each input (initially `low`), update the sender's entry, and send `low` if all remembered inputs are `high`, else `high`.
- Count every pulse enqueued/processed (including the initial button pulse and pulses delivered to untyped sink modules) and multiply the total `low` and `high` counts.

Answer: `819397964` (`part1.py`).

## Part 2

Inspecting the module graph reveals that `rx` is fed by a single conjunction module (`&tg`), whose four inputs (`&ln`, `&db`, `&vq`, `&tf`) each terminate an independent 14-module cyclic subgraph (a 12-bit flip-flop counter with feedback conjunction and inverter) connected to one of the four destinations of `broadcaster`.

Each subgraph fires a `high` pulse into `&tg` on an exact period with zero phase offset (and resets back to `low` by the end of the same button press):

- `tf`: `3923`
- `db`: `3929`
- `vq`: `4007`
- `ln`: `4091`

Because all four `high` pulses arrive at `&tg` before any of the four reset `low` pulses during the press when all cycles align, `&tg` sends a single `low` pulse to `rx` at the least common multiple of the four periods:

`lcm(3923, 3929, 4007, 4091) = 252667369442479` (`part2.py`).
