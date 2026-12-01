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


def decrypt_name(name: str, sector_id: int) -> str:
    shift = sector_id % 26
    return "".join(
        " " if ch == "-" else chr((ord(ch) - ord("a") + shift) % 26 + ord("a"))
        for ch in name
    )


def solve(data: str) -> int:
    for line in data.splitlines():
        if not line.strip():
            continue
        name, sector_id, checksum = parse_room(line)
        if not is_real_room(name, checksum):
            continue
        decrypted = decrypt_name(name, sector_id)
        if "northpole" in decrypted and "object" in decrypted:
            return sector_id
    raise ValueError("North Pole object storage room not found")


if __name__ == "__main__":
    assert decrypt_name("qzmt-zixmtkozy-ivhz", 343) == "very encrypted name"
    data = get_data(day=4, year=2016)
    print(solve(data))
