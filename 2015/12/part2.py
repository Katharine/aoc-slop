import json
from aocd import get_data


def sum_non_red(obj) -> int:
    if isinstance(obj, int) and not isinstance(obj, bool):
        return obj
    if isinstance(obj, list):
        return sum(sum_non_red(item) for item in obj)
    if isinstance(obj, dict):
        if "red" in obj.values():
            return 0
        return sum(sum_non_red(val) for val in obj.values())
    return 0


def solve(data: str) -> int:
    return sum_non_red(json.loads(data))


if __name__ == "__main__":
    assert solve("[1,2,3]") == 6
    assert solve('[1,{"c":"red","b":2},3]') == 4
    assert solve('{"d":"red","e":[1,2,3,4],"f":5}') == 0
    assert solve('[1,"red",5]') == 6

    data = get_data(day=12, year=2015)
    print(solve(data))
