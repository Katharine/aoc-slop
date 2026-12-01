from itertools import combinations
from math import prod
from aocd import get_data


def can_partition(weights: list[int], num_groups: int, target: int) -> bool:
    if num_groups == 1:
        return sum(weights) == target
    if num_groups == 2:
        dp = 1
        mask = (1 << (target + 1)) - 1
        for w in weights:
            dp = (dp | (dp << w)) & mask
            if (dp >> target) & 1:
                return True
        return bool((dp >> target) & 1)

    # General recursive check for >= 3 remaining groups
    # Fix the largest weight in the next group to avoid symmetry
    weights_sorted = sorted(weights, reverse=True)
    first = weights_sorted[0]
    rest = weights_sorted[1:]
    if first > target:
        return False

    def find_group(idx: int, current_sum: int, chosen: set[int]) -> bool:
        if current_sum == target:
            remaining = [rest[i] for i in range(len(rest)) if i not in chosen]
            return can_partition(remaining, num_groups - 1, target)
        if idx == len(rest) or current_sum > target:
            return False
        # Try including rest[idx]
        if current_sum + rest[idx] <= target:
            chosen.add(idx)
            if find_group(idx + 1, current_sum + rest[idx], chosen):
                return True
            chosen.remove(idx)
        return find_group(idx + 1, current_sum, chosen)

    return find_group(0, first, set())


def solve(data: str, num_groups: int = 3) -> int:
    weights = [int(line) for line in data.strip().splitlines()]
    total = sum(weights)
    assert total % num_groups == 0
    target = total // num_groups

    weights_set = set(weights)
    assert len(weights_set) == len(weights), "Duplicate weights not handled by set diff"

    for k in range(1, len(weights) // num_groups + 1):
        candidates = [c for c in combinations(weights, k) if sum(c) == target]
        if not candidates:
            continue
        candidates.sort(key=prod)
        for c in candidates:
            remaining = [w for w in weights if w not in c]
            if can_partition(remaining, num_groups - 1, target):
                return prod(c)

    raise ValueError("No valid partition found")


def main() -> None:
    example = "\n".join(str(x) for x in [1, 2, 3, 4, 5, 7, 8, 9, 10, 11])
    assert solve(example, 3) == 99, f"Example failed: {solve(example, 3)}"

    data = get_data(day=24, year=2015)
    print(solve(data, 3))


if __name__ == "__main__":
    main()
