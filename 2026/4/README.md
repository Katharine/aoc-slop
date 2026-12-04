# 2026 Day 4: Perilous Pier

## Problem Summary

Barcodes consist of the six colors `r`, `o`, `y`, `g`, `b`, `v`, with `?` marking illegible positions that can take any color. Given a target barcode of length $N$, a printer repeats a sequence of $p$ instructions until reaching length $N$. We want the smallest $p \ge 1$ such that some instruction sequence of length $p$ produces a barcode matching every known character.

A period $p$ is valid if and only if, for every residue class $r \in \{0, \dots, p-1\}$, all non-`?` characters at indices $i \equiv r \pmod p$ are identical.

## Part 1 (`part1.py`)

Each line in the input is an independent barcode (up to length 8 across 4,030 lines). For each line, `min_period` tests candidate periods $p = 1, 2, \dots, N$ and checks whether every residue class mod $p$ contains at most one distinct non-`?` color, summing the minimum periods across all lines.

- **Answer**: `8039`

## Part 2 (`part2.py`)

Removing all newlines concatenates the input into a single barcode of length $N = 20{,}000$.

A period $p$ has a conflict if and only if there exists a distance $d = k \cdot p$ ($k \ge 1, d < N$) at which two known positions $i$ and $i + d$ have different colors. Using NumPy FFT-based autocorrelation, we compute for every offset $d$:

- $\text{total\_known\_pairs}[d] = \sum_i [B_i \neq \text{?}] \cdot [B_{i+d} \neq \text{?}]$
- $\text{same\_color\_pairs}[d] = \sum_{c \in \{r,o,y,g,b,v\}} \sum_i [B_i = c] \cdot [B_{i+d} = c]$

Any offset where `same_color_pairs[d] != total_known_pairs[d]` is marked as conflicting (`bad[d] = True`) in $O(N \log N)$ time. We then find the smallest $p \in [1, N]$ with no conflicting multiples `bad[p::p]`.

- **Answer**: `1765`
