# Advent of Code 2023 - Day 2: Cube Conundrum

## Part 1 (`part1.py`)

Each line describes a game (`Game <id>: ...`) consisting of semicolon-separated reveals of red, green, and blue cube counts. A game is possible with a bag containing 12 red, 13 green, and 14 blue cubes if and only if no single revealed subset exceeds the available count for any color.

We parse each game's ID and iterate through its revealed subsets, checking every `(count, color)` pair against the color limits (`{"red": 12, "green": 13, "blue": 14}`). If all reveals are within bounds, we add the game ID to the running total.

- **Answer:** `2879`

## Part 2 (`part2.py`)

For each game, the fewest cubes of each color that must have been in the bag is simply the maximum count observed for each color across all reveals in that game.

We track the running maximum for `red`, `green`, and `blue` per game, compute the set's power (`red * green * blue`), and sum the powers across all games.

- **Answer:** `65122`
