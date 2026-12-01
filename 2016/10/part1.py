from collections import defaultdict, deque
import re

from aocd import get_data

VALUE_RE = re.compile(r"^value (\d+) goes to bot (\d+)$")
RULE_RE = re.compile(
    r"^bot (\d+) gives low to (bot|output) (\d+) and high to (bot|output) (\d+)$"
)


def simulate(data: str) -> tuple[dict[tuple[int, int], int], dict[int, list[int]]]:
    bots: dict[int, list[int]] = defaultdict(list)
    rules: dict[int, tuple[tuple[str, int], tuple[str, int]]] = {}
    outputs: dict[int, list[int]] = defaultdict(list)

    for line in data.strip().splitlines():
        if m := VALUE_RE.match(line):
            val, bot = int(m.group(1)), int(m.group(2))
            bots[bot].append(val)
        elif m := RULE_RE.match(line):
            bot = int(m.group(1))
            low_dest = (m.group(2), int(m.group(3)))
            high_dest = (m.group(4), int(m.group(5)))
            assert bot not in rules, f"Duplicate rule for bot {bot}"
            rules[bot] = (low_dest, high_dest)
        else:
            raise ValueError(f"Unexpected line: {line}")

    ready = deque(bot for bot, chips in bots.items() if len(chips) == 2)
    comparisons: dict[tuple[int, int], int] = {}

    while ready:
        bot = ready.popleft()
        if len(bots[bot]) < 2:
            continue
        assert len(bots[bot]) == 2, f"Bot {bot} has {bots[bot]}"
        low, high = sorted(bots[bot])
        bots[bot].clear()
        comparisons[(low, high)] = bot

        (low_type, low_id), (high_type, high_id) = rules[bot]
        if low_type == "bot":
            bots[low_id].append(low)
            if len(bots[low_id]) == 2:
                ready.append(low_id)
        else:
            outputs[low_id].append(low)

        if high_type == "bot":
            bots[high_id].append(high)
            if len(bots[high_id]) == 2:
                ready.append(high_id)
        else:
            outputs[high_id].append(high)

    return comparisons, dict(outputs)


def solve(data: str, target: tuple[int, int] = (17, 61)) -> int:
    comparisons, _ = simulate(data)
    low, high = sorted(target)
    return comparisons[(low, high)]


EXAMPLE = """\
value 5 goes to bot 2
bot 2 gives low to bot 1 and high to bot 0
value 3 goes to bot 1
bot 1 gives low to output 1 and high to bot 0
bot 0 gives low to output 2 and high to output 0
value 2 goes to bot 2
"""


if __name__ == "__main__":
    ex_comps, ex_outputs = simulate(EXAMPLE)
    assert ex_comps[(2, 5)] == 2
    assert ex_outputs == {0: [5], 1: [2], 2: [3]}
    assert solve(EXAMPLE, (2, 5)) == 2

    data = get_data(day=10, year=2016)
    print(solve(data))
