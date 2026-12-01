# 2024 Day 3: Mull It Over

## Part 1

Scan the corrupted memory string for valid `mul(X,Y)` instructions where `X` and `Y` are 1–3 digit integers, ignoring all other corrupted text. Using `re.findall(r"mul\((\d{1,3}),(\d{1,3})\)", data)` extracts every valid `(X, Y)` pair, and summing `int(x) * int(y)` gives the answer (`175615763`).

## Part 2

Extend the scan across the full memory string (preserving state across newlines) to also recognize `do()` and `don't()` instructions using `re.finditer(r"do\(\)|don't\(\)|mul\((\d{1,3}),(\d{1,3})\)", data)`. Track an `enabled` flag initialized to `True`, toggling it on `do()` and `don't()`, and only accumulating `int(x) * int(y)` for `mul(X,Y)` instructions encountered while `enabled` is `True` (`74361272`).
