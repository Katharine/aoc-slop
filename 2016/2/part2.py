from aocd import get_data

KEYPAD = [
    "..1..",
    ".234.",
    "56789",
    ".ABC.",
    "..D..",
]

MOVES = {
    "U": (-1, 0),
    "D": (1, 0),
    "L": (0, -1),
    "R": (0, 1),
}


def solve(data: str) -> str:
    r, c = 2, 0  # start at "5"
    code = []
    for line in data.strip().splitlines():
        for ch in line.strip():
            dr, dc = MOVES[ch]
            nr, nc = r + dr, c + dc
            if 0 <= nr < 5 and 0 <= nc < 5 and KEYPAD[nr][nc] != ".":
                r, c = nr, nc
        code.append(KEYPAD[r][c])
    return "".join(code)


if __name__ == "__main__":
    example = "ULL\nRRDDD\nLURDL\nUUUUD"
    assert solve(example) == "5DB3", f"Expected 5DB3, got {solve(example)}"

    data = get_data(day=2, year=2016)
    print(solve(data))
