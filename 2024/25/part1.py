from aocd import get_data


def parse(raw: str):
    blocks = raw.replace("\r\n", "\n").strip().split("\n\n")
    locks = []
    keys = []
    max_height = None
    for block in blocks:
        lines = block.splitlines()
        height = len(lines) - 2
        if max_height is None:
            max_height = height
        else:
            assert height == max_height
        width = len(lines[0])
        assert all(len(line) == width for line in lines)

        cols = tuple(sum(1 for r in range(len(lines)) if lines[r][c] == "#") - 1 for c in range(width))
        if lines[0] == "#" * width and lines[-1] == "." * width:
            locks.append(cols)
        elif lines[0] == "." * width and lines[-1] == "#" * width:
            keys.append(cols)
        else:
            raise ValueError(f"Unexpected block:\n{block}")
    return locks, keys, max_height


def solve(raw: str) -> int:
    locks, keys, max_height = parse(raw)
    count = 0
    for lock in locks:
        for key in keys:
            if all(l + k <= max_height for l, k in zip(lock, key)):
                count += 1
    return count


EXAMPLE = """\
#####
.####
.####
.####
.#.#.
.#...
.....

#####
##.##
.#.##
...##
...#.
...#.
.....

.....
#....
#....
#...#
#.#.#
#.###
#####

.....
.....
#.#..
###..
###.#
###.#
#####

.....
.....
.....
#....
#.#..
#.#.#
#####
"""


if __name__ == "__main__":
    assert solve(EXAMPLE) == 3, f"Expected 3, got {solve(EXAMPLE)}"
    data = get_data(day=25, year=2024)
    locks, keys, max_height = parse(data)
    print(f"locks={len(locks)} (unique={len(set(locks))}), keys={len(keys)} (unique={len(set(keys))}), max_height={max_height}")
    print(solve(data))
