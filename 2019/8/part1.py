from aocd import get_data


def solve(data: str, width: int = 25, height: int = 6) -> int:
    data = data.strip()
    layer_size = width * height
    assert len(data) % layer_size == 0
    layers = [data[i : i + layer_size] for i in range(0, len(data), layer_size)]
    best = min(layers, key=lambda layer: layer.count("0"))
    return best.count("1") * best.count("2")


if __name__ == "__main__":
    assert solve("123456789012", 3, 2) == 1
    data = get_data(day=8, year=2019)
    print(solve(data))
