# Advent of Code 2021 - Day 16: Packet Decoder

## Overview

The puzzle input is a hexadecimal-encoded BITS (Buoyancy Interchange Transmission System) message containing a single outermost packet with nested sub-packets. Each hex character expands to 4 bits (preserving leading zeros).

## Packet Parsing

Every packet begins with a 6-bit header:
- **Version** (3 bits)
- **Type ID** (3 bits)

Depending on the type ID:
- **Type ID `4` (Literal value)**: Read 5-bit groups where the first bit indicates whether another group follows (`1`) or this is the final group (`0`). Concatenating the remaining 4-bit nibbles produces the integer literal.
- **Any other Type ID (Operator)**: Read a 1-bit length type ID:
  - `0`: The next 15 bits give the total bit length of the sub-packets; recursively parse sub-packets until that exact bit offset is reached.
  - `1`: The next 11 bits give the count of immediate sub-packets; recursively parse that many sub-packets.

Trailing `0` padding bits after the outermost packet are ignored.

## Part 1 (`part1.py`)

Recursively traverse the parsed packet tree and sum the `version` fields of all packets.

- **Answer**: `984`

## Part 2 (`part2.py`)

Recursively evaluate the packet tree according to each packet's type ID:
- `0`: sum of sub-packet values
- `1`: product of sub-packet values
- `2`: minimum of sub-packet values
- `3`: maximum of sub-packet values
- `4`: literal value
- `5`: `1` if first sub-packet > second sub-packet, else `0`
- `6`: `1` if first sub-packet < second sub-packet, else `0`
- `7`: `1` if first sub-packet == second sub-packet, else `0`

- **Answer**: `1015320896946`

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/16/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2021/16/part2.py
```
