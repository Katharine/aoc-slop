import math
import re
from dataclasses import dataclass
from aocd import get_data


@dataclass
class Monkey:
    items: list[int]
    op: str
    arg: str  # "old" or integer string
    divisor: int
    if_true: int
    if_false: int
    inspections: int = 0

    def inspect(self, old: int) -> int:
        val = old if self.arg == "old" else int(self.arg)
        if self.op == "+":
            return old + val
        if self.op == "*":
            return old * val
        raise ValueError(f"Unknown op: {self.op}")


def parse_monkeys(text: str) -> list[Monkey]:
    monkeys: list[Monkey] = []
    for block in text.strip().split("\n\n"):
        lines = [line.strip() for line in block.splitlines()]
        items = [int(x) for x in re.findall(r"\d+", lines[1])]
        op_match = re.search(r"new = old ([+*]) (\w+)", lines[2])
        assert op_match is not None
        op, arg = op_match.group(1), op_match.group(2)
        divisor = int(re.search(r"\d+", lines[3]).group())
        if_true = int(re.search(r"\d+", lines[4]).group())
        if_false = int(re.search(r"\d+", lines[5]).group())
        monkeys.append(Monkey(items, op, arg, divisor, if_true, if_false))
    return monkeys


def solve(text: str, rounds: int = 10000) -> int:
    monkeys = parse_monkeys(text)
    modulus = math.lcm(*(m.divisor for m in monkeys))
    for _ in range(rounds):
        for monkey in monkeys:
            items = monkey.items
            monkey.items = []
            for item in items:
                monkey.inspections += 1
                worry = monkey.inspect(item) % modulus
                target = monkey.if_true if worry % monkey.divisor == 0 else monkey.if_false
                monkeys[target].items.append(worry)
    counts = sorted((m.inspections for m in monkeys), reverse=True)
    return counts[0] * counts[1]


EXAMPLE = """Monkey 0:
  Starting items: 79, 98
  Operation: new = old * 19
  Test: divisible by 23
    If true: throw to monkey 2
    If false: throw to monkey 3

Monkey 1:
  Starting items: 54, 65, 75, 74
  Operation: new = old + 6
  Test: divisible by 19
    If true: throw to monkey 2
    If false: throw to monkey 0

Monkey 2:
  Starting items: 79, 60, 97
  Operation: new = old * old
  Test: divisible by 13
    If true: throw to monkey 1
    If false: throw to monkey 3

Monkey 3:
  Starting items: 74
  Operation: new = old + 3
  Test: divisible by 17
    If true: throw to monkey 0
    If false: throw to monkey 1
"""


if __name__ == "__main__":
    assert solve(EXAMPLE, rounds=20) == 99 * 103
    assert solve(EXAMPLE, rounds=1000) == 5204 * 5192
    assert solve(EXAMPLE, rounds=10000) == 2713310158
    data = get_data(day=11, year=2022)
    print(solve(data))
