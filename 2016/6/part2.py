from collections import Counter
from aocd import get_data

EXAMPLE = """\
eedadn
drvtee
eandsr
raavrd
atevrs
tsrnev
sdttsa
rasrtv
nssdts
ntnada
svetve
tesnvt
vntsnd
vrdear
dvrsen
enarar"""


def solve(data: str) -> str:
    lines = [line.strip() for line in data.splitlines() if line.strip()]
    return "".join(Counter(col).most_common()[-1][0] for col in zip(*lines))


if __name__ == "__main__":
    assert solve(EXAMPLE) == "advent"
    data = get_data(day=6, year=2016)
    print(solve(data))
