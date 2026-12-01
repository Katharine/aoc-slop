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


def version_sum(packet: Packet) -> int:
    total = packet.version
    if packet.subpackets:
        total += sum(version_sum(sub) for sub in packet.subpackets)
    return total


def solve(data: str) -> int:
    bits = hex_to_bits(data)
    packet, pos = parse_packet(bits, 0)
    assert all(b == "0" for b in bits[pos:]), f"Non-zero trailing bits: {bits[pos:]}"
    return version_sum(packet)


def test() -> None:
    p, _ = parse_packet(hex_to_bits("D2FE28"))
    assert p.version == 6 and p.type_id == 4 and p.value == 2021

    p, _ = parse_packet(hex_to_bits("38006F45291200"))
    assert p.version == 1 and p.type_id == 6
    assert [s.value for s in p.subpackets] == [10, 20]

    p, _ = parse_packet(hex_to_bits("EE00D40C823060"))
    assert p.version == 7 and p.type_id == 3
    assert [s.value for s in p.subpackets] == [1, 2, 3]

    assert solve("8A004A801A8002F478") == 16
    assert solve("620080001611562C8802118E34") == 12
    assert solve("C0015000016115A2E0802F182340") == 23
    assert solve("A0016C880162017C3686B18A3D4780") == 31


if __name__ == "__main__":
    test()
    data = get_data(day=16, year=2021)
    print(solve(data))
