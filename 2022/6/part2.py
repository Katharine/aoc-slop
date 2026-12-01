from aocd import get_data


def solve(data: str, marker_len: int = 14) -> int:
    s = data.strip()
    for i in range(marker_len, len(s) + 1):
        if len(set(s[i - marker_len : i])) == marker_len:
            return i
    raise ValueError("No marker found")


if __name__ == "__main__":
    assert solve("mjqjpqmgbljsphdztnvjfqwrcgsmlb") == 19
    assert solve("bvwbjplbgvbhsrlpgdmjqwftvncz") == 23
    assert solve("nppdvjthqldpwncqszvftbrmjlhg") == 23
    assert solve("nznrnfrfntjfmvfwmzdfjlvtqnbhcprsg") == 29
    assert solve("zcfzfwzzqfrljwzlrfnpqdbhtmscgvjw") == 26

    data = get_data(day=6, year=2022)
    print(solve(data))
