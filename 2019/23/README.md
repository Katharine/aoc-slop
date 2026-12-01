# Advent of Code 2019 - Day 23: Category Six

## Problem Overview

Fifty Intcode computers (addresses `0` through `49`) each run a copy of the same Network Interface Controller (NIC) program and communicate asynchronously via packets `(X, Y)`:

- On boot, each computer reads its unique network address (`0..49`) via an input instruction.
- Sending a packet emits three outputs: `(destination, X, Y)`.
- Receiving a packet reads `X` and `Y` via two consecutive input instructions (or `-1` if the computer's incoming packet queue is empty). All I/O is non-blocking.

## Solution

### Intcode VM & Cooperative Scheduling

Both parts instantiate 50 `IntcodeVM` instances with unbounded memory (`defaultdict(int)`), full Day 9 opcode/relative-mode support, an incoming FIFO integer queue (`deque`, initialized with `[addr]`), and a 3-value output buffer.

Instead of single-stepping one instruction at a time, each VM's `run_until_io()` method executes until it either:
- consumes one input (popping from `in_queue`, or supplying `-1` when empty),
- emits a complete 3-value packet `(dest, x, y)`, or
- halts.

The network loop cycles round-robin over all 50 VMs.

### Part 1 (`part1.py`)

When any computer emits a packet with `dest == 255`, we immediately return its `Y` value (`18513`). Packets addressed to `0..49` have their `x` and `y` values appended to the recipient's FIFO `in_queue`.

### Part 2 (`part2.py`)

Packets sent to address `255` are stored in the NAT (overwriting any previous NAT packet).

We detect network idleness across full round-robin cycles: a cycle is idle if every VM reads `-1` from an empty queue, no packet is emitted, and all incoming queues remain empty. Once the network stays idle for consecutive rounds (and the NAT holds a packet), the NAT injects its stored `(X, Y)` into computer `0`'s queue.

Tracking the `Y` value of each NAT delivery to address `0`, we return the first `Y` value delivered twice in a row (`13286`).

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2019/23/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2019/23/part2.py
```
