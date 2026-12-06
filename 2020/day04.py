"""2020 Day 4: Passport Processing - validazione dei campi dei passaporti."""
import re

from aoc import read_input

EXAMPLE = """ecl:gry pid:860033327 eyr:2020 hcl:#fffffd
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

# "cid" è facoltativo, quindi non compare tra i campi richiesti.
REQUIRED_FIELDS = {"byr", "iyr", "eyr", "hgt", "hcl", "ecl", "pid"}
EYE_COLORS = {"amb", "blu", "brn", "gry", "grn", "hzl", "oth"}

INVALID_EXAMPLE = """eyr:1972 cid:100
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

VALID_EXAMPLE = """pid:087499704 hgt:74in ecl:grn iyr:2012 eyr:2030 byr:1980
hcl:#623a2f

eyr:2029 ecl:blu cid:129 byr:1989
iyr:2014 pid:896056539 hcl:#a97842 hgt:165cm

hcl:#888785
hgt:164cm byr:2001 iyr:2015 cid:88
pid:545766238 ecl:hzl
eyr:2022

iyr:2010 hgt:158cm hcl:#b6652a ecl:blu byr:1944 eyr:2021 pid:093154719
"""


def parse(text):
    """Ogni passaporto (blocchi separati da riga vuota) diventa un dizionario campo -> valore."""
    passports = []
    for block in text.strip().split("\n\n"):
        passports.append(dict(pair.split(":") for pair in block.split()))
    return passports


def has_required_fields(passport):
    return REQUIRED_FIELDS <= passport.keys()


def is_year_between(value, low, high):
    return re.fullmatch(r"\d{4}", value) is not None and low <= int(value) <= high


def is_valid_height(value):
    match = re.fullmatch(r"(\d+)(cm|in)", value)
    if match is None:
        return False
    number, unit = int(match[1]), match[2]
    if unit == "cm":
        return 150 <= number <= 193
    return 59 <= number <= 76


def has_valid_values(passport):
    """Regole del testo per ogni campo richiesto; "cid" è ignorato."""
    return (
        has_required_fields(passport)
        and is_year_between(passport["byr"], 1920, 2002)
        and is_year_between(passport["iyr"], 2010, 2020)
        and is_year_between(passport["eyr"], 2020, 2030)
        and is_valid_height(passport["hgt"])
        and re.fullmatch(r"#[0-9a-f]{6}", passport["hcl"]) is not None
        and passport["ecl"] in EYE_COLORS
        and re.fullmatch(r"\d{9}", passport["pid"]) is not None
    )


def part1(passports):
    return sum(has_required_fields(p) for p in passports)


def part2(passports):
    return sum(has_valid_values(p) for p in passports)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2
    assert part2(parse(INVALID_EXAMPLE)) == 0
    assert part2(parse(VALID_EXAMPLE)) == 4
    data = parse(read_input(4, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
