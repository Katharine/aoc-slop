from aocd import get_data


def solve(data: str) -> int:
    banks = [int(x) for x in data.split()]
    n = len(banks)
    seen = {tuple(banks): 0}
    cycles = 0

    while True:
        blocks = max(banks)
        idx = banks.index(blocks)
        banks[idx] = 0
        q, r = divmod(blocks, n)
        if q:
            for i in range(n):
                banks[i] += q
        for offset in range(1, r + 1):
            banks[(idx + offset) % n] += 1
        cycles += 1
        state = tuple(banks)
        if state in seen:
            return cycles - seen[state]
        seen[state] = cycles


if __name__ == "__main__":
    assert solve("0 2 7 0") == 4
    data = get_data(day=6, year=2017)
    print(solve(data))
