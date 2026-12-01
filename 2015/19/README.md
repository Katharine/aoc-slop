# Advent of Code 2015 - Day 19: Medicine for Rudolph

## Part 1 (`part1.py`)

We are given a list of string replacement rules `src => dst` and a medicine molecule string, and asked how many distinct molecules can be produced by applying exactly one replacement.

For each rule `(src, dst)`, we scan all occurrences of `src` in the molecule using `str.find`, splice `dst` in place of `src`, and add the resulting string to a `set`. The answer is the cardinality of that set (`576`).

## Part 2 (`part2.py`)

Starting from a single electron `e`, we need the minimum number of replacement steps to produce the target medicine molecule.

### Approach

The replacement rules form a context-free grammar over atomic tokens (`e` or `[A-Z][a-z]?`). In `part2.py`, we solve the problem generally and exactly using a **CYK-style dynamic programming parser** with minimum derivation step counts:

1. Tokenize the rules and target molecule into atoms.
2. Binarize every rule `A -> X1 X2 ... Xk` ($k > 2$) using deduplicated helper non-terminals (charging step cost `1` on the top production and `0` on helper productions), while keeping unit and binary rules with cost `1`.
3. Fill `dp[i][j][sym]` = minimum number of steps to derive `tokens[i:j]` from `sym`, pruning splits to only spans containing symbols that can appear on the left-hand side of a binary production.
4. Read the exact minimum steps from `dp[0][n]["e"]`.

### Grammar Structure Verification

Every rule in the puzzle input matches one of four shapes:
- `X => A B`
- `X => A Rn B Ar`
- `X => A Rn B Y C Ar`
- `X => A Rn B Y C Y D Ar`

Notice `Rn`, `Ar`, and `Y` act like parentheses and comma separators that never appear on a left-hand side. Each rule increases `len(tokens) - count(Rn) - count(Ar) - 2 * count(Y)` by exactly `1`, so every valid derivation from `e` has length:

$$\text{steps} = N - \#\text{Rn} - \#\text{Ar} - 2 \cdot \#\text{Y} - 1$$

Our exact CYK parser confirms this invariant directly on the input (`207` steps for `292` tokens), while also handling arbitrary grammars such as the puzzle examples (`HOH` -> `3`, `HOHOHO` -> `6`).
