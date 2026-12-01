# Advent of Code 2019 — Day 25: Cryostasis

## Overview

Day 25 runs an interactive ASCII text-adventure game inside an Intcode virtual machine. A droid explores Santa's starship (`north`/`south`/`east`/`west`, `take`, `drop`, `inv`) to find a combination of collectible items matching the exact required weight to pass the **Pressure-Sensitive Floor** and obtain the main airlock password.

## Part 1 (`part1.py`)

Rather than playing manually, `part1.py` solves the puzzle fully automatically using a cloneable Intcode VM:

1. **Automated Ship Mapping (BFS)**: Starting from the initial room (`Hull Breach`), the solver runs a breadth-first search by cloning the VM state along every unexplored door without picking up any items. Whenever moving through a door triggers an `Alert!` and bounces the droid back, that room and direction are recorded as the `Security Checkpoint` and the exit leading to the `Pressure-Sensitive Floor` (`west`). This maps all 19 accessible rooms and records the shortest path to each.
2. **Safe Item Detection**: For each item found across the ship, the solver clones the VM in that item's room, issues `take <item>` with an instruction-step cap, and verifies that:
   - the VM does not halt or time out (automatically rejecting `photons`, `escape pod`, `molten lava`, and `infinite loop`), and
   - the droid can still successfully leave the room through an exit (automatically rejecting `giant electromagnet`).
   This isolates all 8 safe items (`whirled peas`, `mutex`, `bowl of rice`, `astronaut ice cream`, `ornament`, `tambourine`, `mug`, `easter egg`).
3. **Gray-Code Weight Search**: The solver collects all 8 safe items on a single VM instance, navigates to the `Security Checkpoint`, and iterates through all $2^8$ subsets of carried items in Gray-code order (requiring only a single `take` or `drop` command per subset). For each subset, it clones the VM and steps `west` onto the `Pressure-Sensitive Floor` until the `Alert!` disappears.

The exact matching combination is `mutex`, `astronaut ice cream`, `tambourine`, and `easter egg`, unlocking the cockpit and revealing the airlock password: **`295944`**.

## Part 2

As the final puzzle of Advent of Code 2019, Part 2 requires collecting all 49 prior stars and aligning the warp drive to claim the 50th star (no additional code needed).
