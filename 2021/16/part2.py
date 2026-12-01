import math
from dataclasses import dataclass
from aocd import get_data


@dataclass
class Packet:
    version: int
    type_id: int
    value: int | None = None
    subpackets: list["Packet"] | None = None


def hex_to_bits(hex_str: str) -> str:
    s = hex_str.strip()
    return "".join(f"{int(c, 16):04b}" for c in s)


def parse_packet(bits: str, pos: int = 0) -> tuple[Packet, int]:
    version = int(bits[pos : pos + 3], 2)
    type_id = int(bits[pos + 3 : pos + 6], 2)
    pos += 6

    if type_id == 4:
        val_bits = []
        while True:
            group = bits[pos : pos + 5]
            pos += 5
            val_bits.append(group[1:])
            if group[0] == "0":
                break
        return Packet(version=version, type_id=type_id, value=int("".join(val_bits), 2)), pos

    length_type_id = bits[pos]
    pos += 1
    subpackets: list[Packet] = []

    if length_type_id == "0":
        sub_len = int(bits[pos : pos + 15], 2)
        pos += 15
        end_pos = pos + sub_len
        while pos < end_pos:
            sub, pos = parse_packet(bits, pos)
            subpackets.append(sub)
        assert pos == end_pos, f"Expected pos {end_pos}, got {pos}"
    else:
        sub_count = int(bits[pos : pos + 11], 2)
        pos += 11
        for _ in range(sub_count):
            sub, pos = parse_packet(bits, pos)
            subpackets.append(sub)

    return Packet(version=version, type_id=type_id, subpackets=subpackets), pos


def evaluate(packet: Packet) -> int:
    if packet.type_id == 4:
        assert packet.value is not None
        return packet.value

    assert packet.subpackets is not None
    vals = [evaluate(sub) for sub in packet.subpackets]

    if packet.type_id == 0:
        return sum(vals)
    if packet.type_id == 1:
        return math.prod(vals)
    if packet.type_id == 2:
        return min(vals)
    if packet.type_id == 3:
        return max(vals)
    if packet.type_id == 5:
        assert len(vals) == 2
        return 1 if vals[0] > vals[1] else 0
    if packet.type_id == 6:
        assert len(vals) == 2
        return 1 if vals[0] < vals[1] else 0
    if packet.type_id == 7:
        assert len(vals) == 2
        return 1 if vals[0] == vals[1] else 0

    raise ValueError(f"Unknown type_id: {packet.type_id}")


def solve(data: str) -> int:
    bits = hex_to_bits(data)
    packet, pos = parse_packet(bits, 0)
    assert all(b == "0" for b in bits[pos:]), f"Non-zero trailing bits: {bits[pos:]}"
    return evaluate(packet)


def test() -> None:
    assert solve("C200B40A82") == 3
    assert solve("04005AC33890") == 54
    assert solve("880086C3E88112") == 7
    assert solve("CE00C43D881120") == 9
    assert solve("D8005AC2A8F0") == 1
    assert solve("F600BC2D8F") == 0
    assert solve("9C005AC2F8F0") == 0
    assert solve("9C0141080250320F1802104A08") == 1


if __name__ == "__main__":
    test()
    data = get_data(day=16, year=2021)
    print(solve(data))
