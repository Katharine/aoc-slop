# Advent of Code 2024 - Day 17: Chronospatial Computer

## Part 1

Part 1 implements the 3-bit computer specified in the puzzle:
- Three arbitrary-precision integer registers `A`, `B`, and `C`.
- An instruction pointer `ip` starting at `0`, advancing by `2` per instruction (except when `jnz` jumps) and halting when `ip >= len(program)`.
- Literal operands (`0..7`) and combo operands (`0..3` literal, `4..6` reading registers `A`, `B`, `C`).
- All eight opcodes (`adv`, `bxl`, `bst`, `jnz`, `bxc`, `out`, `bdv`, `cdv`), using right bit-shifts (`a >> combo(operand)`) for integer division by powers of two.

Running the simulator on the input produces `2,1,0,1,7,2,5,0,3`.

## Part 2

Inspecting the puzzle program (`2,4,1,7,7,5,0,3,4,4,1,7,5,5,3,0`):

```text
0: bst A   ; B = A & 7
2: bxl 7   ; B = B ^ 7
4: cdv B   ; C = A >> B
6: adv 3   ; A = A >> 3
8: bxc     ; B = B ^ C
10: bxl 7  ; B = B ^ 7
12: out B  ; output B & 7
14: jnz 0  ; repeat while A != 0
```

Each loop iteration overwrites `B` and `C` before reading them, outputs one 3-bit value determined solely by the current value of `A`, shifts `A` right by 3 bits (`adv 3`), and loops until `A == 0`.

Consequently, for any valid initial `A`, the suffix of the program output starting from iteration `t` depends only on `A >> (3 * t)`. We construct `A` in 3-bit (octal) chunks from most significant to least significant: at each step `length = 1..len(program)`, we extend every surviving prefix `a_prefix` by all `d in 0..7` (skipping `cand == 0`), run the program on `(a_prefix << 3) | d`, and keep all candidates whose output equals `program[-length:]`. Taking the minimum surviving candidate at `length == len(program)` yields the lowest positive `A` that reproduces the entire program: `267265166222235`.

## Files

- `part1.py` — 3-bit computer interpreter and Part 1 solver (with unit tests for all prompt examples).
- `part2.py` — Octal suffix-matching search for the lowest self-reproducing initial register `A`.
