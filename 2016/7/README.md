# Advent of Code 2016 — Day 7: Internet Protocol Version 7

## Approach

Each IPv7 address alternates between supernet sequences (outside `[...]`) and hypernet sequences (inside `[...]`). Splitting each line on `[` and `]` via `re.split(r"[\[\]]", ip)` places supernets at even indices (`parts[0::2]`) and hypernets at odd indices (`parts[1::2]`).

### Part 1 (`part1.py`) — TLS (ABBA)

An IP supports TLS if:
- At least one supernet contains a 4-character ABBA (`s[i] == s[i+3]`, `s[i+1] == s[i+2]`, and `s[i] != s[i+1]`), and
- No hypernet contains an ABBA.

Scanning every 4-character sliding window in each segment yields the count of TLS-supporting IPs (**105**).

### Part 2 (`part2.py`) — SSL (ABA / BAB)

An IP supports SSL if some 3-character ABA (`a, b, a` with `a != b`) appears in a supernet and its inverted BAB (`b, a, b`) appears in a hypernet. Using a 3-character sliding window captures overlapping sequences (such as `zaz` and `zbz` in `zazbz`). Collecting all `(a, b)` pairs from supernets and hypernets into sets and checking whether `(b, a)` appears in the hypernet set yields the count of SSL-supporting IPs (**258**).

## Running

```bash
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/7/part1.py
AOCD_DIR=~/.config/aoc26-automated uv run python 2016/7/part2.py
```
