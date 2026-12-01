# Advent of Code 2020 - Day 20: Jurassic Jigsaw

## Problem Summary

We are given a collection of $10 \times 10$ square monochrome tiles (144 tiles forming a $12 \times 12$ grid in the puzzle input), each randomly rotated and/or flipped. Adjacent tiles share an identical border, while outermost borders do not match any other tile.

## Part 1 (`part1.py`)

- **Canonical edge matching**: Each tile has four borders (top, right, bottom, left). Because a tile can be rotated or flipped, we represent each border canonically as `min(edge, edge[::-1])` and index tiles by their canonical borders.
- **Corner identification & full assembly**: Corner tiles are uniquely identified as having exactly two borders shared with another tile (and two unmatched outer borders). To verify correctness and prepare for Part 2, we also assemble the full $N \times N$ board row by row: place one corner at `(0, 0)` oriented so its top and left borders are unmatched, then iteratively pick each remaining tile from the candidate pool matching the required top and/or left borders and orient it to fit.
- Multiply the IDs of the four corner tiles to get the answer: `8581320593371`.

## Part 2 (`part2.py`)

- **Image stitching**: Using the assembled $N \times N$ tile grid from Part 1, strip the 1-cell border from every tile (reducing each $10 \times 10$ tile to $8 \times 8$) and concatenate them into a single $8N \times 8N$ image.
- **Sea monster detection**: Search all 8 dihedral orientations (4 rotations $\times$ 2 flips) of the stitched image for the $3 \times 20$ sea monster pattern (matching all 15 `#` offsets).
- **Water roughness**: In the unique orientation containing sea monsters, collect all `#` coordinates belonging to any matched sea monster into a set and subtract its size from the total number of `#` cells in the image to get the answer: `2031`.
