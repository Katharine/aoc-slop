# 2024 Day 24: Crossed Wires

## Part 1

The input describes a combinational boolean circuit (DAG) of `AND`, `OR`, and `XOR` gates with initial binary values on input wires.

- **Approach**: Parse the initial wire values into a memoization dictionary and the gate definitions into a map from output wire to `(a, op, b)`. Recursively evaluate each `z` wire (caching intermediate wire results) and assemble the output bits (`z00` as LSB) into a decimal integer.
- **Solution**: [part1.py](part1.py)
- **Answer**: `56278503604006`

## Part 2

The circuit is a 45-bit ripple-carry adder computing `x + y -> z` (`x00..x44`, `y00..y44`, `z00..z45`, 222 gates total), with four disjoint pairs of gate outputs swapped.

- **Approach**: Walk through the ripple-carry adder bit by bit from bit `0` to bit `44`:
  - Bit `0` is a half adder: `x00 XOR y00 -> z00` and `x00 AND y00 -> c00`.
  - Each bit `i >= 1` is a full adder:
    - `p_i = x_i XOR y_i`, `g_i = x_i AND y_i`
    - `z_i = p_i XOR c_{i-1}`
    - `r_i = p_i AND c_{i-1}`
    - `c_i = g_i OR r_i` (with `c_44 == z45`)
  - Whenever an expected gate lookup fails or outputs to the wrong wire, identify the uniquely matching partner wire in the corresponding `XOR`/`OR` gate (or the expected `z_i`), swap the two gate outputs, and continue.
  - Finally, verify both structurally (exact canonical ripple-carry adder at every bit) and functionally (edge cases, single-bit carries, and randomized 45-bit additions) that the repaired circuit computes `x + y` accurately.
- **Solution**: [part2.py](part2.py)
- **Answer**: `bhd,brk,dhg,dpd,nbf,z06,z23,z38`
