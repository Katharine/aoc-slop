from aocd import get_data


def solve(data: str, marker_len: int = 4) -> int:
    s = data.strip()
    for i in range(marker_len, len(s) + 1):
        if len(set(s[i - marker_len : i])) == marker_len:
            return i
    raise ValueError("No marker found")


if __name__ == "__main__":
    assert solve("mjqjpqmgbljsphdztnvjfqwrcgsmlb") == 7
    assert solve("bvwbjplbgvbhsrlpgdmjqwftvncz") == 5
    assert solve("nppdvjthqldpwncqszvftbrmjlhg") == 6
    assert solve("nznrnfrfntjfmvfwmzdfjlvtqnbhcprsg") == 10
    assert solve("zcfzfwzzqfrljwzlrfnpqdbhtmscgvjw") == 11

    data = get_data(day=6, year=2022)
    print(solve(data))
