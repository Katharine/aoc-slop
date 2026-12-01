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
    parsed = [parse(line) for line in lines]
    best = 0
    for i, a in enumerate(parsed):
        for j, b in enumerate(parsed):
            if i == j:
                continue
            m = magnitude(add(a, b))
            if m > best:
                best = m
    return best


def test() -> None:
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
    assert solve(homework) == 3993


if __name__ == "__main__":
    test()
    data = get_data(day=18, year=2021)
    print(solve(data))
