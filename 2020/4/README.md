# Advent of Code 2020 - Day 4: Passport Processing

## Problem Summary

Passport records in the batch input are separated by blank lines, and each record consists of whitespace-separated `key:value` pairs. Eight fields are defined (`byr`, `iyr`, `eyr`, `hgt`, `hcl`, `ecl`, `pid`, `cid`), with `cid` treated as optional.

## Part 1 (`part1.py`)

Split the input on `\n\n` into passport blocks, split each block on whitespace to extract field keys, and count how many passports contain all seven required fields (`byr`, `iyr`, `eyr`, `hgt`, `hcl`, `ecl`, `pid`).

- **Answer:** `226`

## Part 2 (`part2.py`)

In addition to requiring all seven mandatory fields to be present, validate each field's value against its strict format and range rules:

- `byr`: 4 digits (`[0-9]{4}`), `1920 <= value <= 2002`
- `iyr`: 4 digits (`[0-9]{4}`), `2010 <= value <= 2020`
- `eyr`: 4 digits (`[0-9]{4}`), `2020 <= value <= 2030`
- `hgt`: number followed by `cm` (`150 <= n <= 193`) or `in` (`59 <= n <= 76`)
- `hcl`: `#` followed by 6 lowercase hex characters (`#[0-9a-f]{6}`)
- `ecl`: one of `amb`, `blu`, `brn`, `gry`, `grn`, `hzl`, `oth`
- `pid`: 9 digits including leading zeroes (`[0-9]{9}`)
- `cid`: ignored whether present or missing

Count the passports that pass both the presence check and all seven field validators.

- **Answer:** `160`
