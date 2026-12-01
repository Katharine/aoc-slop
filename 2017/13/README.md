# Advent of Code 2017 - Day 13: Packet Scanners

## Problem Overview

A firewall consists of layers at integer depths, each with a security scanner oscillating back and forth over a range $r \ge 2$ (moving one step per picosecond). A scanner starts at position $0$ at $t = 0$ and returns to position $0$ every $P = 2(r - 1)$ picoseconds (or $P = 1$ if $r = 1$). A packet travels across the firewall at one layer per picosecond and is caught at layer $d$ if the scanner is at position $0$ when the packet arrives.

## Part 1 (`part1.py`)

When departing immediately ($t = 0$), the packet reaches layer $d$ at picosecond $t = d$. It is caught if and only if:

$$d \bmod P = 0$$

Summing $d \times r$ over all caught layers yields the trip severity: **`1580`**.

## Part 2 (`part2.py`)

With an initial departure delay $\Delta \ge 0$, the packet reaches layer $d$ at picosecond $t = \Delta + d$. To pass through the entire firewall undetected, every layer (including depth $0$, even though its Part 1 severity is $0$) must satisfy:

$$(\Delta + d) \bmod P \neq 0$$

To find the minimum valid $\Delta$ quickly, `part2.py` sorts constraints by period $P$ and builds the exact set of surviving residues modulo the running $\operatorname{lcm}$ of the smaller periods (up to a modulus cap of $100{,}000$). It then iterates through multiples of that modulus in strictly increasing order and returns the first candidate satisfying all remaining larger-period constraints: **`3943252`**.
