# Advent of Code 2016 - Day 25: Clock Signal

## Part 1

The puzzle provides an assembunny program (extending the Day 12 instruction set with `out x` to transmit a value to the clock signal) and asks for the lowest positive integer initial value for register `a` that produces an infinite alternating clock signal `0, 1, 0, 1, ...`.

### Analysis

Decompiling the input program:
- **Lines 0–7**: Computes `d = a + 15 * 170 = a + 2550`.
- **Lines 8–29**: Sets `a = d`, then repeatedly divides `a` by 2 and transmits the remainder `a % 2` via `out b`. Once `a` reaches `0`, it reloads `a = d` and repeats forever.

Thus the program infinitely outputs the binary digits of `d = a + 2550` from least significant bit to most significant bit. To produce `0, 1, 0, 1, ...` forever (including across the wraparound from MSB back to LSB), `d` must have the alternating binary pattern `1010...10_2` (even bit length, starting with `1` and ending with `0`).

The smallest such number strictly greater than `2550` is `101010101010_2 = 2730`, giving:

$$a = 2730 - 2550 = 180$$

### Implementation

[part1.py](part1.py) implements an assembunny interpreter that searches positive integers `a = 1, 2, ...` and verifies an infinite alternating signal via exact state-cycle detection at `out` instructions: tracking `(ip, a, b, c, d, expected_bit)` guarantees the output repeats `0, 1, 0, 1, ...` forever once a state recurs.

**Answer**: `180`

## Part 2

Day 25 Part 2 is the final star of Advent of Code 2016: with all 49 other stars collected, completing Part 1 automatically unlocks and claims the 50th star (`done`), activating the antenna signal for Santa's sleigh.
