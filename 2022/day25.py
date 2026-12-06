"""2022 Day 25: Full of Hot Air - numeri SNAFU (base 5 bilanciata, cifre da -2 a 2)."""
from aoc import read_input

EXAMPLE = """1=-0-2
12111
2=0=
21
2=01
111
20012
112
1=-1=
1-12
12
1=
122
"""

DIGIT_VALUES = {"=": -2, "-": -1, "0": 0, "1": 1, "2": 2}
VALUE_DIGITS = {value: digit for digit, value in DIGIT_VALUES.items()}


def parse(text):
    return text.split()


def snafu_to_int(snafu):
    number = 0
    for digit in snafu:
        number = number * 5 + DIGIT_VALUES[digit]
    return number


def int_to_snafu(number):
    """Come la base 5 normale, ma i resti 3 e 4 diventano -2 e -1 con un riporto."""
    digits = []
    while number > 0:
        remainder = (number + 2) % 5 - 2
        digits.append(VALUE_DIGITS[remainder])
        number = (number - remainder) // 5
    return "".join(reversed(digits)) or "0"


def part1(numbers):
    return int_to_snafu(sum(snafu_to_int(n) for n in numbers))


if __name__ == "__main__":
    assert snafu_to_int("1=-0-2") == 1747
    assert int_to_snafu(314159265) == "1121-1110-1=0"
    assert part1(parse(EXAMPLE)) == "2=-1=0"
    data = parse(read_input(25, 2022))
    print("part1:", part1(data))
