import re
from collections import defaultdict
from aocd import get_data


def parse_sleep_minutes(data: str) -> dict[int, list[int]]:
    lines = sorted(line.strip() for line in data.splitlines() if line.strip())
    sleep_counts: dict[int, list[int]] = defaultdict(lambda: [0] * 60)

    current_guard: int | None = None
    sleep_start: int | None = None

    for line in lines:
        m = re.match(r"\[(\d{4}-\d{2}-\d{2}) (\d{2}):(\d{2})\] (.+)", line)
        assert m is not None, f"Unparsed line: {line}"
        hour = int(m.group(2))
        minute = int(m.group(3))
        event = m.group(4)

        if event.startswith("Guard #"):
            assert sleep_start is None, f"Guard started while previous still asleep: {line}"
            current_guard = int(re.search(r"#(\d+)", event).group(1))
        elif event == "falls asleep":
            assert current_guard is not None and sleep_start is None, f"Bad falls asleep: {line}"
            assert hour == 0, f"Unexpected hour for falls asleep: {line}"
            sleep_start = minute
        elif event == "wakes up":
            assert current_guard is not None and sleep_start is not None, f"Bad wakes up: {line}"
            assert hour == 0, f"Unexpected hour for wakes up: {line}"
            assert minute >= sleep_start, f"Wake before sleep: {line}"
            for t in range(sleep_start, minute):
                sleep_counts[current_guard][t] += 1
            sleep_start = None
        else:
            raise ValueError(f"Unknown event: {line}")

    assert sleep_start is None, "Ended while still asleep"
    return sleep_counts


def solve(data: str) -> int:
    sleep_counts = parse_sleep_minutes(data)
    _, best_guard, best_minute = max(
        (count, guard, minute)
        for guard, counts in sleep_counts.items()
        for minute, count in enumerate(counts)
    )
    return best_guard * best_minute


if __name__ == "__main__":
    example = """
[1518-11-01 00:00] Guard #10 begins shift
[1518-11-01 00:05] falls asleep
[1518-11-01 00:25] wakes up
[1518-11-01 00:30] falls asleep
[1518-11-01 00:55] wakes up
[1518-11-01 23:58] Guard #99 begins shift
[1518-11-02 00:40] falls asleep
[1518-11-02 00:50] wakes up
[1518-11-03 00:05] Guard #10 begins shift
[1518-11-03 00:24] falls asleep
[1518-11-03 00:29] wakes up
[1518-11-04 00:02] Guard #99 begins shift
[1518-11-04 00:36] falls asleep
[1518-11-04 00:46] wakes up
[1518-11-05 00:03] Guard #99 begins shift
[1518-11-05 00:45] falls asleep
[1518-11-05 00:55] wakes up
"""
    assert solve(example) == 4455, f"Example failed: {solve(example)}"

    data = get_data(day=4, year=2018)
    print(solve(data))
