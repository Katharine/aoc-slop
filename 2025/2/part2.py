from aocd import get_data


def solve(data: str) -> int:
    ranges = []
    for part in data.replace("\n", "").split(","):
        part = part.strip()
        if not part:
            continue
        lo_s, hi_s = part.split("-")
        ranges.append((int(lo_s), int(hi_s)))

    total = 0
    for lo, hi in ranges:
        invalid = set()
        min_len = max(2, len(str(lo)))
        max_len = len(str(hi))
        for length in range(min_len, max_len + 1):
            for k in range(1, length // 2 + 1):
                if length % k != 0:
                    continue
                mult = (10**length - 1) // (10**k - 1)
                x_min = max(10 ** (k - 1), (lo + mult - 1) // mult)
                x_max = min(10**k - 1, hi // mult)
                for x in range(x_min, x_max + 1):
                    invalid.add(x * mult)
        total += sum(invalid)
    return total


if __name__ == "__main__":
    example = (
        "11-22,95-115,998-1012,1188511880-1188511890,222220-222224,"
        "1698522-1698528,446443-446449,38593856-38593862,565653-565659,"
        "824824821-824824827,2121212118-2121212124"
    )
    assert solve(example) == 4174379265, f"Expected 4174379265, got {solve(example)}"

    data = get_data(day=2, year=2025)
    print(solve(data))
