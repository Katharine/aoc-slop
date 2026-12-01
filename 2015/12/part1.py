import json
from aocd import get_data


def sum_numbers(obj) -> int:
    if isinstance(obj, int) and not isinstance(obj, bool):
        return obj
    if isinstance(obj, list):
        return sum(sum_numbers(item) for item in obj)
    if isinstance(obj, dict):
        return sum(sum_numbers(val) for val in obj.values())
    return 0


def solve(data: str) -> int:
    return sum_numbers(json.loads(data))


if __name__ == "__main__":
    assert solve("[1,2,3]") == 6
    assert solve('{"a":2,"b":4}') == 6
    assert solve("[[[3]]]") == 3
    assert solve('{"a":{"b":4},"c":-1}') == 3
    assert solve('{"a":[-1,1]}') == 0
    assert solve('[-1,{"a":1}]') == 0
    assert solve("[]") == 0
    assert solve("{}") == 0

    data = get_data(day=12, year=2015)
    print(solve(data))
