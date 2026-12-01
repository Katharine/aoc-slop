# 2019 Day 8: Space Image Format

## Problem Summary

An image of dimensions `25 × 6` (`150` pixels per layer) is encoded as a flat string of digits (`0`, `1`, `2`), arranged row by row within each layer and layer by layer from front to back.

## Part 1 (`part1.py`)

Split the input string into chunks of `25 * 6 = 150` digits, one per layer. Find the layer with the fewest `'0'` digits and multiply its count of `'1'` digits by its count of `'2'` digits.

- **Answer**: `1950`

## Part 2 (`part2.py`)

Interpret `0` as black, `1` as white, and `2` as transparent. For each pixel position `0..149`, scan the layers from front to back and select the first non-transparent (`!= '2'`) pixel. Reshape the resulting `150` pixels into `6` rows of `25` characters and render `'1'` as `#` and `'0'` as a space to read the hidden BIOS password:

```text
#### #  #  ##  #  # #    
#    # #  #  # #  # #    
###  ##   #  # #### #    
#    # #  #### #  # #    
#    # #  #  # #  # #    
#    #  # #  # #  # #### 
```

- **Answer**: `FKAHL`
