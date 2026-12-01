from collections import Counter
import re

from aocd import get_data

ROOM_RE = re.compile(r"^([a-z-]+)-(\d+)\[([a-z]{5})\]$")


def parse_room(line: str) -> tuple[str, int, str]:
    match = ROOM_RE.match(line.strip())
    if not match:
        raise ValueError(f"Invalid room line: {line!r}")
    return match.group(1), int(match.group(2)), match.group(3)


def is_real_room(name: str, checksum: str) -> bool:
    counts = Counter(name.replace("-", ""))
    expected = "".join(
        letter for letter, _ in sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    )
    return checksum == expected


def solve(data: str) -> int:
    total = 0
    for line in data.splitlines():
        if not line.strip():
            continue
        name, sector_id, checksum = parse_room(line)
        if is_real_room(name, checksum):
            total += sector_id
    return total


if __name__ == "__main__":
    example = "\n".join(
        [
            "aaaaa-bbb-z-y-x-123[abxyz]",
            "a-b-c-d-e-f-g-h-987[abcde]",
            "not-a-real-room-404[oarel]",
            "totally-real-room-200[decoy]",
        ]
    )
    assert solve(example) == 1514
    data = get_data(day=4, year=2016)
    print(solve(data))
