import re

from aocd import get_data

REQUIRED_FIELDS = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
VALID_ECL = {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}


def parse_passports(data: str) -> list[dict[str, str]]:
    passports = []
    for block in data.strip().split("\n\n"):
        fields = {}
        for token in block.split():
            key, value = token.split(":", 1)
            fields[key] = value
        passports.append(fields)
    return passports


def valid_year(value: str, lo: int, hi: int) -> bool:
    return bool(re.fullmatch(r"[0-9]{4}", value)) and lo <= int(value) <= hi


def valid_hgt(value: str) -> bool:
    m = re.fullmatch(r"([0-9]+)(cm|in)", value)
    if not m:
        return False
    num = int(m.group(1))
    unit = m.group(2)
    if unit == "cm":
        return 150 <= num <= 193
    return 59 <= num <= 76


def valid_hcl(value: str) -> bool:
    return bool(re.fullmatch(r"#[0-9a-f]{6}", value))


def valid_ecl(value: str) -> bool:
    return value in VALID_ECL


def valid_pid(value: str) -> bool:
    return bool(re.fullmatch(r"[0-9]{9}", value))


def is_valid_passport(passport: dict[str, str]) -> bool:
    if not REQUIRED_FIELDS.issubset(passport.keys()):
        return False
    return (
        valid_year(passport["byr"], 1920, 2002)
        and valid_year(passport["iyr"], 2010, 2020)
        and valid_year(passport["eyr"], 2020, 2030)
        and valid_hgt(passport["hgt"])
        and valid_hcl(passport["hcl"])
        and valid_ecl(passport["ecl"])
        and valid_pid(passport["pid"])
    )


def solve(data: str) -> int:
    return sum(is_valid_passport(p) for p in parse_passports(data))


INVALID_EXAMPLES = """\
eyr:1972 cid:100
hcl:#18171d ecl:amb hgt:170 pid:186cm iyr:2018 byr:1926

iyr:2019
hcl:#602927 eyr:1967 hgt:170cm
ecl:grn pid:012533040 byr:1946

hcl:dab227 iyr:2012
ecl:brn hgt:182cm pid:021572410 eyr:2020 byr:1992 cid:277

hgt:59cm ecl:zzz
eyr:2038 hcl:74454a iyr:2023
pid:3556412378 byr:2007
"""

VALID_EXAMPLES = """\
pid:087499704 hgt:74in ecl:grn iyr:2012 eyr:2030 byr:1980
hcl:#623a2f

eyr:2029 ecl:blu cid:129 byr:1989
iyr:2014 pid:896056539 hcl:#a97842 hgt:165cm

hcl:#888785
hgt:164cm byr:2001 iyr:2015 cid:88
pid:545766238 ecl:hzl
eyr:2022

iyr:2010 hgt:158cm hcl:#b6652a ecl:blu byr:1944 eyr:2021 pid:093154719
"""

if __name__ == "__main__":
    assert valid_year("2002", 1920, 2002)
    assert not valid_year("2003", 1920, 2002)
    assert valid_hgt("60in")
    assert valid_hgt("190cm")
    assert not valid_hgt("190in")
    assert not valid_hgt("190")
    assert valid_hcl("#123abc")
    assert not valid_hcl("#123abz")
    assert not valid_hcl("123abc")
    assert valid_ecl("brn")
    assert not valid_ecl("wat")
    assert valid_pid("000000001")
    assert not valid_pid("0123456789")
    assert solve(INVALID_EXAMPLES) == 0
    assert solve(VALID_EXAMPLES) == 4

    data = get_data(day=4, year=2020)
    print(solve(data))
