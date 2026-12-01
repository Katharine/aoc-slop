# 2019 Day 21: Springdroid Adventure

## Overview

The puzzle input is an Intcode program that runs an ASCII interface for programming a *springdroid* using *springscript* (up to 15 boolean instructions using `AND`, `OR`, `NOT`, read-only tile sensors, temporary register `T`, and jump register `J`). A jump carries the droid 4 tiles forward (landing on tile `D`).

## Part 1 (`WALK`)

In `WALK` mode, the springdroid senses 4 tiles ahead: `A` (1 tile), `B` (2 tiles), `C` (3 tiles), and `D` (4 tiles).

We should jump whenever there is a hole within the next three tiles (`A`, `B`, or `C`) and the landing tile `D` is solid ground:

```text
J = (!A | !B | !C) & D
```

Springscript (6 instructions):

```text
NOT A J
NOT B T
OR T J
NOT C T
OR T J
AND D J
WALK
```

Running this in `part1.py` reports hull damage **`19356081`**.

## Part 2 (`RUN`)

In `RUN` mode, the springdroid gains extended sensors up to 9 tiles ahead (`E` through `I`).

Jumping early onto `D` can now be a trap if neither stepping forward to `E` (distance 5) nor immediately jumping again to `H` (distance 8) is possible. Extending the jump condition to require at least one escape route after landing on `D` gives:

```text
J = (!A | !B | !C) & D & (E | H)
```

Springscript (10 instructions):

```text
NOT A J
NOT B T
OR T J
NOT C T
OR T J
AND D J
NOT E T
NOT T T
OR H T
AND T J
RUN
```

Running this in `part2.py` reports hull damage **`1141901823`**.
