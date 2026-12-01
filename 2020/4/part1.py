from aocd import get_data

REQUIRED_FIELDS = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}


def parse_passports(data: str) -> list[dict[str, str]]:
    passports = []
    for block in data.strip().split("\n\n"):
        fields = {}
        for token in block.split():
            key, value = token.split(":", 1)
            fields[key] = value
        passports.append(fields)
    return passports


def solve(data: str) -> int:
    return sum(
        REQUIRED_FIELDS.issubset(passport.keys())
        for passport in parse_passports(data)
    )


EXAMPLE = """\
ecl:gry pid:860033327 eyr:2020 hcl:#fffffd
byr:1937 iyr:2017 cid:147 hgt:183cm

iyr:2013 ecl:amb cid:350 eyr:2023 pid:028048884
hcl:#cfa07d byr:1929

hcl:#ae17e1 iyr:2013
eyr:2024
ecl:brn pid:760753108 byr:1931
hgt:179cm

hcl:#cfa07d eyr:2025 pid:166559648
iyr:2011 ecl:brn hgt:59in
"""

if __name__ == "__main__":
    assert solve(EXAMPLE) == 2
    data = get_data(day=4, year=2020)
    print(solve(data))
