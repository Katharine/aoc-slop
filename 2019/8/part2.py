from aocd import get_data


def decode_image(data: str, width: int = 25, height: int = 6) -> list[str]:
    data = data.strip()
    layer_size = width * height
    assert len(data) % layer_size == 0
    layers = [data[i : i + layer_size] for i in range(0, len(data), layer_size)]
    pixels = []
    for i in range(layer_size):
        pixel = next(layer[i] for layer in layers if layer[i] != "2")
        pixels.append(pixel)
    return ["".join(pixels[r * width : (r + 1) * width]) for r in range(height)]


def render(rows: list[str]) -> str:
    return "\n".join(row.replace("0", " ").replace("1", "#") for row in rows)


if __name__ == "__main__":
    assert decode_image("0222112222120000", 2, 2) == ["01", "10"]
    data = get_data(day=8, year=2019)
    rows = decode_image(data)
    print(render(rows))
