# 2024 Day 9: Disk Fragmenter

## Problem Summary

A dense disk map alternates between digits representing file lengths (assigned sequential IDs `0, 1, 2, ...`) and free space lengths. After compacting the disk, the filesystem checksum is the sum of `position * file_id` over all occupied blocks.

## Part 1 (`part1.py`)

We expand the dense disk map into a flat list of block IDs (`-1` for free space) and compact it using two pointers: `left` scans forward for the next free block while `right` scans backward for the last occupied block, moving one block at a time until `left >= right`. Finally, we compute the checksum over all remaining occupied blocks.

- **Answer**: `6366665108136`

## Part 2 (`part2.py`)

Whole files are considered once in decreasing order of file ID and moved to the leftmost free span to their left that can fit the entire file.

We store free spans grouped by span length in min-heaps ordered by starting block position (merging any initially adjacent free spans caused by zero-length files). Because files are processed in strictly decreasing order of original position and only ever move left, space vacated by a moved file can never be used by any subsequent file and does not need to be added back or coalesced. For each file, we check all heaps with `size >= file_len` to find the minimum starting position strictly less than the file's current position, pop it, push any leftover free space back into the corresponding length heap, and add the file's arithmetic-series contribution to the checksum directly.

- **Answer**: `6398065450842`
