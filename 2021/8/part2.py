from aocd import get_data


def decode_line(line: str) -> int:
    patterns_str, outputs_str = line.split(" | ")
    patterns = [frozenset(p) for p in patterns_str.split()]
    outputs = [frozenset(o) for o in outputs_str.split()]

    by_len: dict[int, list[frozenset[str]]] = {}
    for p in patterns:
        by_len.setdefault(len(p), []).append(p)

    d1 = by_len[2][0]
    d7 = by_len[3][0]
    d4 = by_len[4][0]
    d8 = by_len[7][0]

    len6 = by_len[6]
    d9 = next(p for p in len6 if d4 < p)
    d0 = next(p for p in len6 if p != d9 and d1 < p)
    d6 = next(p for p in len6 if p != d9 and p != d0)

    len5 = by_len[5]
    d3 = next(p for p in len5 if d1 < p)
    d5 = next(p for p in len5 if p != d3 and p < d6)
    d2 = next(p for p in len5 if p != d3 and p != d5)

    lookup = {
        d0: 0,
        d1: 1,
        d2: 2,
        d3: 3,
        d4: 4,
        d5: 5,
        d6: 6,
        d7: 7,
        d8: 8,
        d9: 9,
    }
    assert len(lookup) == 10

    val = 0
    for o in outputs:
        val = val * 10 + lookup[o]
    return val


def solve(data: str) -> int:
    return sum(decode_line(line) for line in data.strip().splitlines())


SMALL_EXAMPLE = "acedgfb cdfbe gcdfa fbcad dab cefabd cdfgeb eafb cagedb ab | cdfeb fcadb cdfeb cdbaf"

LARGE_EXAMPLE = """\
be cfbegad cbdgef fgaecd cgeb fdcge agebfd fecdb fabcd edb | fdgacbe cefdb cefbgd gcbe
edbfga begcd cbg gc gcadebf fbgde acbgfd abcde gfcbed gfec | fcgedb cgb dgebacf gc
fgaebd cg bdaec gdafb agbcfd gdcbef bgcad gfac gcb cdgabef | cg cg fdcagb cbg
fbegcd cbd adcefb dageb afcb bc aefdc ecdab fgdeca fcdbega | efabcd cedba gadfec cb
aecbfdg fbg gf bafeg dbefa fcge gcbea fcaegb dgceab fcbdga | gecf egdcabf bgf bfgea
fgeab ca afcebg bdacfeg cfaedg gcfdb baec bfadeg bafgc acf | gebdcfa ecba ca fadegcb
dbcfg fgd bdegcaf fgec aegbdf ecdfab fbedc dacgb gdcebf gf | cefg dcbef fcge gbcadfe
bdfegc cbegaf gecbf dfcage bdacg ed bedf ced adcbefg gebcd | ed bcgafe cdgba cbgef
egadfb cdbfeg cegd fecab cgb gbdefca cg fgcdab egfdb bfceg | gbdfcae bgc cg cgb
gcafb gcf dcaebfg ecagb gf abcdeg gaef cafbge fdbac fegbdc | fgae cfgab fg bagce
"""


if __name__ == "__main__":
    assert decode_line(SMALL_EXAMPLE) == 5353
    expected = [8394, 9781, 1197, 9361, 4873, 8418, 4548, 1625, 8717, 4315]
    assert [decode_line(line) for line in LARGE_EXAMPLE.strip().splitlines()] == expected
    assert solve(LARGE_EXAMPLE) == 61229
    print(solve(get_data(day=8, year=2021)))
