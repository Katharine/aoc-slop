from aocd import get_data


def solve(step: int, iterations: int = 2017) -> int:
    buf = [0]
    pos = 0
    for v in range(1, iterations + 1):
        pos = (pos + step) % len(buf) + 1
        buf.insert(pos, v)
    return buf[(pos + 1) % len(buf)]


if __name__ == "__main__":
    assert solve(3, 2017) == 638
    step = int(get_data(day=17, year=2017).strip())
    print(solve(step, 2017))
