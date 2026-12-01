# Agent Guide: Advent of Code 2026 (`curl` + `aocd`)

- **Problem prose**: Fetch raw HTML from `https://adventofcode.com/2026/day/{n}` directly with `curl` and read it as-is. Do **not** use `aocd` structured prose/example helpers (`_get_prose`, `Page.from_raw`, `puzzle.examples`).
- **Input & submission**: Use `aocd` (`advent-of-code-data` v2.2.1), always passing `day` and `year` explicitly (never rely on `from aocd import data` filename introspection).
- **Auth**: Session token is stored in `~/.config/aocd/token`, loaded automatically by `aocd` (unless `AOC_SESSION` is set). Never print or log the token.

---

## Workflow

### 1. Fetch Part 1 HTML (`curl`)

```bash
curl -fsS -b "session=$(cat ~/.config/aocd/token)" \
  "https://adventofcode.com/2026/day/${DAY}" -o "day${DAY}_part1.html"
```

Read `day{DAY}_part1.html` directly (do not strip or re-parse it into structured objects). Puzzles unlock at **00:00 EST**; HTTP 404 means the day is still locked—wait rather than polling.

### 2. Fetch Input Data (`aocd`)

```python
from aocd import get_data

data = get_data(day=n, year=2026)  # CLI equivalent: aocd {n} 2026
```

- Cached permanently at `~/.config/aocd/<user_id>/2026_{day:02d}_input.txt` (zero network requests after first fetch).
- Strips only trailing `\r\n`, preserving leading/trailing spaces on lines.
- Raises `PuzzleLockedError` if locked; pass `block="q"` to wait quietly until unlock.

### 3. Solve & Submit Part 1

Extract examples directly from `day{DAY}_part1.html`, test your solver on all examples and edge cases, then submit with **`reopen=False`** (prevents `aocd` from calling `webbrowser.open()` in headless environments):

```python
from aocd import submit
from aocd.models import Puzzle

submit(answer_a, part="a", day=n, year=2026, reopen=False)

puzzle = Puzzle(year=2026, day=n)
assert puzzle.answered_a, puzzle.submit_results[-1]
```

- `aocd` logs submissions in `2026_{day:02d}_post.json` and locally blocks (returning `None`, no HTTP POST) duplicate guesses, already-solved parts, and guesses violating prior `"too high"` / `"too low"` feedback.
- On a wrong answer, check `puzzle.submit_results[-1]["message"]` for too-high/too-low hints and debug before retrying.

### 4. Fetch Part 2 HTML (`curl`)

After Part 1 is accepted, re-fetch the page **with the session cookie** (required to view the unlocked Part 2):

```bash
curl -fsS -b "session=$(cat ~/.config/aocd/token)" \
  "https://adventofcode.com/2026/day/${DAY}" -o "day${DAY}_part2.html"
```

Read `--- Part Two ---` directly from `day{DAY}_part2.html`. *(Note: AoC 2026 has 12 days / 24 stars; on Day 12, `aocd` automatically claims Part 2 with `"done"` once 23 stars are collected.)*

### 5. Solve & Submit Part 2

Reuse the same cached `get_data(day=n, year=2026)`, verify against Part 2 examples from `day{DAY}_part2.html`, and submit:

```python
submit(answer_b, part="b", day=n, year=2026, reopen=False)
assert Puzzle(year=2026, day=n).answered_b
```

`aocd` refuses to submit `answer_b == answer_a` or empty/`None` values (`AocdError`).

---

## Rate Limits & Cooldowns

- **Request discipline**: A normal day requires **5 requests total** (`curl` Part 1, `aocd` input, `aocd` Part 1 submit, `curl` Part 2, `aocd` Part 2 submit; plus a one-time `/settings` lookup). Keep saved HTML files locally, rely on `aocd`'s disk cache, and never poll before unlock.
- **`aocd` client-side HTTP limiter**: Per-process sliding window of **4 requests / 3 seconds**; exceeding it logs a warning and sleeps with exponential backoff (`0.16s`, doubling up to `10s`). Avoid bursty short-lived subprocess loops that bypass this in-memory limiter.
- **AoC submission cooldowns & `aocd` auto-retry**: Wrong answers trigger escalating server cooldowns (**1m → 5m → 10m → 15m+**). If you submit during cooldown (`"You gave an answer too recently"`), `aocd` **automatically parses the wait time, runs `time.sleep()`, and retries**—which can block for minutes and trigger tool timeouts. Verify thoroughly locally, never brute-force, and check `puzzle.submit_results[-1]["when"]` before retrying.

## Key Errors

- **`DeadTokenError`** (or missing `--- Part Two ---` after Part 1 succeeds): Token expired/invalid—stop and ask the user for a new one.
- **`PuzzleLockedError` / HTTP 404**: Not unlocked yet (00:00 EST).
- **`AocdError`**: HTTP error, `None`/empty answer, or `answer_b == answer_a`.
