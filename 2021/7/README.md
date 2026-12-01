# 2021 Day 7: The Treachery of Whales

## Problem Summary

Given a list of crab submarine horizontal positions $x_1, x_2, \dots, x_n$, find the integer alignment position $t$ that minimizes total fuel spent across all crabs, and report that minimum fuel.

## Part 1 (`part1.py`)

Each 1-unit horizontal step costs 1 unit of fuel, so the total cost is the $L_1$ distance:

$$f_1(t) = \sum_{i=1}^n |x_i - t|$$

This sum is minimized at the median of the positions (for an even number of crabs, any integer between the two middle values achieves the same minimum). Sorting the positions and picking `positions[len(positions) // 2]` computes the optimal total fuel in $O(n \log n)$ time.

- **Answer**: `336040`

## Part 2 (`part2.py`)

Moving $d = |x_i - t|$ steps now costs $1 + 2 + \dots + d = \frac{d(d+1)}{2}$ fuel, giving total cost:

$$f_2(t) = \sum_{i=1}^n \frac{|x_i - t|(|x_i - t| + 1)}{2}$$

Consider the forward difference $\Delta(t) = f_2(t + 1) - f_2(t)$:
- Every crab with $x_i \le t$ moves 1 step farther, increasing its cost by $(t + 1 - x_i)$.
- Every crab with $x_i \ge t + 1$ moves 1 step closer, decreasing its cost by $(x_i - t)$.

Summing over all crabs yields:

$$\Delta(t) = \sum_{i=1}^n (t - x_i) + \#\{i : x_i \le t\} = n(t - \bar{x}) + n_{\le t}$$

Since $0 \le n_{\le t} \le n$:
- For $t = \lfloor \bar{x} \rfloor - 1$, $t - \bar{x} \le -1 \implies \Delta(t) \le 0$, so $f_2(\lfloor \bar{x} \rfloor) \le f_2(\lfloor \bar{x} \rfloor - 1)$.
- For $t = \lceil \bar{x} \rceil$, $t - \bar{x} \ge 0 \implies \Delta(t) \ge 0$, so $f_2(\lceil \bar{x} \rceil + 1) \ge f_2(\lceil \bar{x} \rceil)$.

Because $f_2$ is convex, an optimal integer target $t$ is guaranteed to be either $\lfloor \bar{x} \rfloor$ or $\lfloor \bar{x} \rfloor + 1$. Checking both candidates solves Part 2 in $O(n)$ time.

- **Answer**: `94813675`
