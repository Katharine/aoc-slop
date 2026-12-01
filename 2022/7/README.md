# 2022 Day 7: No Space Left On Device

## Overview

We parse a shell session transcript of `cd` and `ls` commands to reconstruct the filesystem tree and compute the cumulative size of every directory.

Each directory is keyed by its full path tuple (with `()` representing `/`) so identically named subdirectories in different branches remain distinct. Files are stored by `(dir_path, filename) -> size` so repeated `ls` invocations in the same directory do not double-count files. Each file's size is then accumulated into its containing directory and all ancestor prefixes.

## Part 1 (`part1.py`)

Sum the total sizes of all directories whose total size is at most `100,000`.

- Answer: `1084134`

## Part 2 (`part2.py`)

Given a total disk capacity of `70,000,000` and a required free space of `30,000,000`, compute the space deficit:

```text
needed = 30,000,000 - (70,000,000 - sizes[()])
```

Then find the minimum directory size among all directories with `size >= needed`.

- Answer: `6183184`
