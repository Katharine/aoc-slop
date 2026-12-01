# Advent of Code 2019 - Day 11: Space Police

## Overview

We build an emergency hull painting robot controlled by an Intcode computer (supporting the full Day 9 specification: opcodes 1–9 and 99, position/immediate/relative parameter modes, arbitrary large integers, and dynamically expandable zero-initialized memory).

The robot navigates an infinite 2D grid of panels starting at `(0, 0)` facing up (`(0, -1)` in screen coordinates). On each step:
1. The Intcode program requests camera input: `0` for black, `1` for white.
2. The program outputs two values:
   - The new color to paint the current panel (`0` = black, `1` = white).
   - The turn direction (`0` = left 90°, `1` = right 90°).
3. The robot turns and moves forward one panel, repeating until the Intcode program halts (`99`).

## Part 1 (`part1.py`)

Starting on an all-black grid (`start_color = 0`), we track painted panels in a dictionary mapping `(x, y)` coordinates to their latest color. Since panels are inserted into the dictionary whenever painted, `len(panels)` after halting gives the exact number of panels painted at least once.

- **Answer**: `2293`

## Part 2 (`part2.py`)

Starting with only the initial panel `(0, 0)` painted white (`start_color = 1`), we run the same robot simulation and render the bounding box of all panels that end up white (`#` for white, space for black). The rendered hull image displays an 8-letter registration identifier:

```
 ##  #  # #     ##  ###  ###   ##  #   
#  # #  # #    #  # #  # #  # #  # #   
#  # #### #    #    #  # #  # #  # #   
#### #  # #    #    ###  ###  #### #   
#  # #  # #    #  # #    # #  #  # #   
#  # #  # ####  ##  #    #  # #  # ####
```

- **Answer**: `AHLCPRAL`
