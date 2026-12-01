# Agent Guide: Advent of Code (`curl` + `aocd`)

- **Environment**: Managed with `uv` (`pyproject.toml`, `uv.lock`, `.python-version` pinned to Python `3.14`, virtualenv at `.venv/`). Run Python scripts and CLI tools via `uv run` with `AOCD_DIR=~/.config/aoc26-automated` (e.g., `AOCD_DIR=~/.config/aoc26-automated uv run python ...` or `AOCD_DIR=~/.config/aoc26-automated uv run aocd {day} {year}`).
- **Sandbox execution**: Run `curl` (needs network access and `~/.config/aoc26-automated/curl.cfg`), `uv run` (needs `uv`, its managed Python, `~/.config/aoc26-automated/`, and network for `aocd`), and write/network `git` commands (`git add`, `git commit`, `git push`, since `.git/` writes and network are blocked in the sandbox) directly with `BypassSandbox: true` instead of trying them in the sandbox first. Keep purely local read-only commands (e.g., `date`, `git status`) sandboxed. Avoid command substitutions (`$(...)`, backticks) in shell commands so command prefix permissions match cleanly in unattended runs.
- **Problem prose**: Fetch raw HTML from `https://adventofcode.com/{year}/day/{day}` directly with `curl` and read it as-is. Do **not** use `aocd` structured prose/example helpers (`_get_prose`, `Page.from_raw`, `puzzle.examples`).
- **Input & submission**: Use `aocd` (`advent-of-code-data` v2.2.1, installed in `.venv`), always passing `day` and `year` explicitly (never rely on `from aocd import data` filename introspection).
- **Auth & `aocd` directory**: This project uses a dedicated `aocd` directory at `~/.config/aoc26-automated` (separate from the default `~/.config/aocd`), with the session token stored at `~/.config/aoc26-automated/token` and a matching `curl` config at `~/.config/aoc26-automated/curl.cfg` (`cookie = "session=<token>"`).
  - For `aocd`, always set `AOCD_DIR=~/.config/aoc26-automated` so `aocd` reads `~/.config/aoc26-automated/token` and stores its caches (`token2id.json`, inputs, submissions) there instead of `~/.config/aocd` (note that `AOC_SESSION` or `AOCD_CONFIG_DIR`, if set in the environment, take precedence over `AOCD_DIR/token`).
  - For `curl`, pass `-K ~/.config/aoc26-automated/curl.cfg` (do **not** use `$(cat ...)` command substitution, which disables command prefix matching).
  - Never print, log, or commit the token or `curl.cfg`.

---

## Repository Layout

- `README.md`: Overview of the repository.
- `AGENTS.md`: This workflow guide.
- `pyproject.toml`, `uv.lock`, `.python-version`: `uv` project definition (Python `3.14`, `advent-of-code-data>=2.2.1`, plus pre-installed solvers/math libraries: `z3-solver`, `networkx`, `numpy`, `scipy`, `sympy`, `shapely`).
- `.gitignore`: Ignores `.venv/`, `.cache/`, fetched `day*_part*.html` / `*_input.txt`, and Python/macOS artifacts.
- `<year>/<day>/`: Per-year, per-day solution directories (e.g., `2026/1/part1.py`, `2026/1/part2.py`, `2026/1/README.md`).
- `.venv/` *(gitignored)*: Local `uv` virtual environment.
- `.cache/` *(gitignored)*: Local directory for fetched puzzle HTML (`{year}_day{day}_part1.html`, `{year}_day{day}_part2.html`) and any temporary/input files—keep these out of the repo root.
- `~/.config/aoc26-automated/` *(outside repo)*: Dedicated `aocd` directory holding `token`, `curl.cfg`, `token2id.json`, and cached puzzle inputs/submissions.

## Solutions & Languages

- **Year and day directories**: Place solutions in a year subdirectory with a subdirectory for each day (`{year}/{day}/`, e.g., `2026/1/`, `2026/2/`, etc.). Once a part is solved, write the solution for each part into that directory (e.g., `part1.py`, `part2.py`).
- **Assume a fresh day (no probing)**: Assume the current day's directory and files (`{year}/{day}/`, `.cache/{year}_day{day}_part*.html`, etc.) do not yet exist—go ahead and optimistically fetch/create them directly without checking or listing directories first.
- **Flexible workflow**: You may write the solution file while working on the problem, or—for small problems, to save time—solve it first (e.g., invoking `python` directly) and write the solution file afterwards. The choice is yours.
- **Prioritize speed over polish**: Total task time (including thinking, editing files, etc.) is more important than elegance. It is not necessary to clean up after yourself (e.g., removing debug prints or tidying code/temp files)—once an answer is known, carry on immediately.
- **Any language**: Python is not mandatory; other languages are acceptable (use appropriate filenames such as `part1.rs`, `part1.go`, etc.). Whenever `aocd` is invoked—whether via Python or CLI—always specify `AOCD_DIR=~/.config/aoc26-automated`.
- **No auto-submission**: Solution code must **not** submit answers automatically. Always keep solution files computation-only and run submission as a separate step.
- **Document, commit & push after finishing the full day**: Only *after* the entire day is completed (both Part 1 and Part 2 accepted—not after Part 1 alone), write a `README.md` in that day's subdirectory (`{year}/{day}/README.md`) explaining the solution, then commit and push that day's directory (`git add {year}/{day}/`, `git commit`, `git push`).

---

## Workflow

### 1. Fetch Part 1 HTML (`curl`)

```bash
curl --create-dirs -fsS -K ~/.config/aoc26-automated/curl.cfg \
  "https://adventofcode.com/${YEAR}/day/${DAY}" -o ".cache/${YEAR}_day${DAY}_part1.html"
```

Read `.cache/${YEAR}_day${DAY}_part1.html` directly (do not strip or re-parse it into structured objects). Puzzles unlock at **00:00 EST**; HTTP 404 means the day is still locked—wait rather than polling. Keep fetched HTML and any scratch/input files in `.cache/`, not the repo root.

### 2. Fetch Input Data (`aocd`)

Run with `AOCD_DIR=~/.config/aoc26-automated` via `uv run`:

```python
from aocd import get_data

data = get_data(day=day, year=year)  # CLI equivalent: AOCD_DIR=~/.config/aoc26-automated uv run aocd {day} {year}
```

- Cached permanently at `~/.config/aoc26-automated/<user_id>/{year}_{day:02d}_input.txt` (zero network requests after first fetch). Do not save `*_input.txt` files in the repo root (if you need a local copy for another language, write it under `.cache/`).
- Strips only trailing `\r\n`, preserving leading/trailing spaces on lines.
- Raises `PuzzleLockedError` if locked; pass `block="q"` to wait quietly until unlock.

### 3. Solve & Submit Part 1

Extract examples directly from `.cache/${YEAR}_day${DAY}_part1.html`, test your solver on all examples and edge cases, and then submit **as a separate step** (never inside the solution code itself), running with `AOCD_DIR=~/.config/aoc26-automated uv run python ...` and **`reopen=False`** (prevents `aocd` from calling `webbrowser.open()` in headless environments):

```python
from aocd import submit
from aocd.models import Puzzle

submit(answer_a, part="a", day=day, year=year, reopen=False)

puzzle = Puzzle(year=year, day=day)
assert puzzle.answered_a, puzzle.submit_results[-1]
```

- `aocd` logs submissions in `~/.config/aoc26-automated/<user_id>/{year}_{day:02d}_post.json` and locally blocks (returning `None`, no HTTP POST) duplicate guesses, already-solved parts, and guesses violating prior `"too high"` / `"too low"` feedback.
- On a wrong answer, check `puzzle.submit_results[-1]["message"]` for too-high/too-low hints and debug before retrying.
- Ensure the Part 1 solution is saved in `{year}/{day}/` (e.g., `{year}/{day}/part1.py`).

### 4. Fetch Part 2 HTML (`curl`)

After Part 1 is accepted, re-fetch the page **with the session cookie via `~/.config/aoc26-automated/curl.cfg`** (required to view the unlocked Part 2):

```bash
curl --create-dirs -fsS -K ~/.config/aoc26-automated/curl.cfg \
  "https://adventofcode.com/${YEAR}/day/${DAY}" -o ".cache/${YEAR}_day${DAY}_part2.html"
```

Read `--- Part Two ---` directly from `.cache/${YEAR}_day${DAY}_part2.html`. *(Note: AoC 2025+ has 12 days / 24 stars—on Day 12, `aocd` automatically claims Part 2 with `"done"` once 23 stars are collected; earlier years have 25 days / 50 stars.)*

### 5. Solve & Submit Part 2

Reuse the same cached `get_data(day=day, year=year)`, verify against Part 2 examples from `.cache/${YEAR}_day${DAY}_part2.html`, and submit **as a separate step** (with `AOCD_DIR=~/.config/aoc26-automated uv run python ...`):

```python
submit(answer_b, part="b", day=day, year=year, reopen=False)
assert Puzzle(year=year, day=day).answered_b
```

`aocd` refuses to submit `answer_b == answer_a` or empty/`None` values (`AocdError`). Ensure the Part 2 solution is saved in `{year}/{day}/` (e.g., `{year}/{day}/part2.py`).

### 6. Document, Commit & Push (After Full Day Completion)

Only **after both Part 1 and Part 2 are completed and accepted** (do not spend time on this between parts):

1. Create `{year}/{day}/README.md` explaining the solution for both parts.
2. Stage, commit, and push that day's directory (run `git add`, `git commit`, and `git push` with `BypassSandbox: true`):

```bash
git add {year}/{day}/
git commit -m "{year} Day {day}: <puzzle title>"
git push
```

---

## Rate Limits & Cooldowns

- **Request discipline**: A normal day requires **5 requests total** (`curl` Part 1, `aocd` input, `aocd` Part 1 submit, `curl` Part 2, `aocd` Part 2 submit; plus a one-time `/settings` lookup). Keep saved HTML files locally, rely on `aocd`'s disk cache, and never poll before unlock.
- **`aocd` client-side HTTP limiter**: Per-process sliding window of **4 requests / 3 seconds**; exceeding it logs a warning and sleeps with exponential backoff (`0.16s`, doubling up to `10s`). Avoid bursty short-lived subprocess loops that bypass this in-memory limiter.
- **AoC submission cooldowns & `aocd` auto-retry**: Wrong answers trigger escalating server cooldowns (**1m → 5m → 10m → 15m+**). If you submit during cooldown (`"You gave an answer too recently"`), `aocd` **automatically parses the wait time, runs `time.sleep()`, and retries**—which can block for minutes and trigger tool timeouts. Verify thoroughly locally, never brute-force, and check `puzzle.submit_results[-1]["when"]` before retrying.

## Key Errors

- **`AocdError: Missing session ID`**: `AOCD_DIR=~/.config/aoc26-automated` was not set (or `~/.config/aoc26-automated/token` is missing/empty).
- **`DeadTokenError`** (or missing `--- Part Two ---` after Part 1 succeeds): Token expired/invalid—stop and ask the user for a new one.
- **`PuzzleLockedError` / HTTP 404**: Not unlocked yet (00:00 EST).
- **`AocdError`**: HTTP error, `None`/empty answer, or `answer_b == answer_a`.
