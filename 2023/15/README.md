# Advent of Code 2023 - Day 15: Lens Library

## Part 1

The **HASH** algorithm maps any string to an integer in `0..255` by starting at `0` and, for each character, updating `val = ((val + ord(ch)) * 17) % 256`.

Parsing the comma-separated initialization sequence (ignoring newlines) and summing `hash_str(step)` across all steps produces **`522547`** ([`part1.py`](part1.py)).

## Part 2

The **HASHMAP** procedure maintains 256 ordered boxes (`0..255`), each holding labeled lenses with focal lengths:

- `label-` removes `label` from box `hash_str(label)` if present, shifting remaining lenses forward without reordering.
- `label=focal` updates the focal length in place if `label` is already in box `hash_str(label)`, or appends it to the back of the box otherwise.

Python's built-in `dict` preserves insertion order on updates and deletions, directly modeling each box. Summing `(box_idx + 1) * slot_idx * focal` across all boxes and lenses yields **`229271`** ([`part2.py`](part2.py)).
