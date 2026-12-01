from aocd import get_data


def parse(line: str) -> list[list[int]]:
    nums = []
    depth = 0
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if c == "[":
            depth += 1
            i += 1
        elif c == "]":
            depth -= 1
            i += 1
        elif c == ",":
            i += 1
        elif c.isdigit():
            j = i
            while j < n and line[j].isdigit():
                j += 1
            nums.append([int(line[i:j]), depth])
            i = j
        else:
            i += 1
    return nums


def to_str(nums: list[list[int]]) -> str:
    stack: list[tuple[str, int]] = []
    for v, d in nums:
        s = str(v)
        while stack and stack[-1][1] == d:
            ls, _ = stack.pop()
            s = f"[{ls},{s}]"
            d -= 1
        stack.append((s, d))
    return stack[0][0]


def explode_once(nums: list[list[int]]) -> bool:
    for i in range(len(nums) - 1):
        if nums[i][1] >= 5 and nums[i][1] == nums[i + 1][1]:
            if i > 0:
                nums[i - 1][0] += nums[i][0]
            if i + 2 < len(nums):
                nums[i + 2][0] += nums[i + 1][0]
            nums[i : i + 2] = [[0, nums[i][1] - 1]]
            return True
    return False


def split_once(nums: list[list[int]]) -> bool:
    for i, (v, d) in enumerate(nums):
        if v >= 10:
            nums[i : i + 1] = [[v // 2, d + 1], [(v + 1) // 2, d + 1]]
            return True
    return False


def reduce_num(nums: list[list[int]]) -> list[list[int]]:
    while True:
        if explode_once(nums):
            continue
        if split_once(nums):
            continue
        break
    return nums


def add(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    res = [[v, d + 1] for v, d in a] + [[v, d + 1] for v, d in b]
    return reduce_num(res)


def magnitude(nums: list[list[int]]) -> int:
    stack: list[tuple[int, int]] = []
    for v, d in nums:
        while stack and stack[-1][1] == d:
            lv, _ = stack.pop()
            v = 3 * lv + 2 * v
            d -= 1
        stack.append((v, d))
    return stack[0][0]


def solve(data: str) -> int:
    lines = [line.strip() for line in data.strip().splitlines() if line.strip()]
    cur = parse(lines[0])
    for line in lines[1:]:
        cur = add(cur, parse(line))
    return magnitude(cur)


def test() -> None:
    # Single explode examples
    for inp, exp in [
        ("[[[[[9,8],1],2],3],4]", "[[[[0,9],2],3],4]"),
        ("[7,[6,[5,[4,[3,2]]]]]", "[7,[6,[5,[7,0]]]]"),
        ("[[6,[5,[4,[3,2]]]],1]", "[[6,[5,[7,0]]],3]"),
        ("[[3,[2,[1,[7,3]]]],[6,[5,[4,[3,2]]]]]", "[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]"),
        ("[[3,[2,[8,0]]],[9,[5,[4,[3,2]]]]]", "[[3,[2,[8,0]]],[9,[5,[7,0]]]]"),
    ]:
        n = parse(inp)
        assert explode_once(n)
        assert to_str(n) == exp, f"{to_str(n)} != {exp}"

    # Addition reduction example
    res = add(parse("[[[[4,3],4],4],[7,[[8,4],9]]]"), parse("[1,1]"))
    assert to_str(res) == "[[[[0,7],4],[[7,8],[6,0]]],[8,1]]"

    # List sums
    def sum_lines(s: str) -> str:
        lines = [l.strip() for l in s.strip().splitlines() if l.strip()]
        c = parse(lines[0])
        for l in lines[1:]:
            c = add(c, parse(l))
        return to_str(c)

    assert sum_lines("[1,1]\n[2,2]\n[3,3]\n[4,4]") == "[[[[1,1],[2,2]],[3,3]],[4,4]]"
    assert sum_lines("[1,1]\n[2,2]\n[3,3]\n[4,4]\n[5,5]") == "[[[[3,0],[5,3]],[4,4]],[5,5]]"
    assert sum_lines("[1,1]\n[2,2]\n[3,3]\n[4,4]\n[5,5]\n[6,6]") == "[[[[5,0],[7,4]],[5,5]],[6,6]]"

    larger = """
[[[0,[4,5]],[0,0]],[[[4,5],[2,6]],[9,5]]]
[7,[[[3,7],[4,3]],[[6,3],[8,8]]]]
[[2,[[0,8],[3,4]]],[[[6,7],1],[7,[1,6]]]]
[[[[2,4],7],[6,[0,5]]],[[[6,8],[2,8]],[[2,1],[4,5]]]]
[7,[5,[[3,8],[1,4]]]]
[[2,[2,2]],[8,[8,1]]]
[2,9]
[1,[[[9,3],9],[[9,0],[0,7]]]]
[[[5,[7,4]],7],1]
[[[[4,2],2],6],[8,7]]
"""
    assert sum_lines(larger) == "[[[[8,7],[7,7]],[[8,6],[7,7]]],[[[0,7],[6,6]],[8,7]]]"

    # Magnitude examples
    for inp, exp in [
        ("[9,1]", 29),
        ("[1,9]", 21),
        ("[[9,1],[1,9]]", 129),
        ("[[1,2],[[3,4],5]]", 143),
        ("[[[[0,7],4],[[7,8],[6,0]]],[8,1]]", 1384),
        ("[[[[1,1],[2,2]],[3,3]],[4,4]]", 445),
        ("[[[[3,0],[5,3]],[4,4]],[5,5]]", 791),
        ("[[[[5,0],[7,4]],[5,5]],[6,6]]", 1137),
        ("[[[[8,7],[7,7]],[[8,6],[7,7]]],[[[0,7],[6,6]],[8,7]]]", 3488),
    ]:
        assert magnitude(parse(inp)) == exp

    # Homework example
    homework = """
[[[0,[5,8]],[[1,7],[9,6]]],[[4,[1,2]],[[1,4],2]]]
[[[5,[2,8]],4],[5,[[9,9],0]]]
[6,[[[6,2],[5,6]],[[7,6],[4,7]]]]
[[[6,[0,7]],[0,9]],[4,[9,[9,0]]]]
[[[7,[6,4]],[3,[1,3]]],[[[5,5],1],9]]
[[6,[[7,3],[3,2]]],[[[3,8],[5,7]],4]]
[[[[5,4],[7,7]],8],[[8,3],8]]
[[9,3],[[9,9],[6,[4,9]]]]
[[2,[[7,7],7]],[[5,8],[[9,3],[0,2]]]]
[[[[5,2],5],[8,[3,7]]],[[5,[7,5]],[4,4]]]
"""
    assert sum_lines(homework) == "[[[[6,6],[7,6]],[[7,7],[7,0]]],[[[7,7],[7,7]],[[7,8],[9,9]]]]"
    assert solve(homework) == 4140


if __name__ == "__main__":
    test()
    data = get_data(day=18, year=2021)
    print(solve(data))
