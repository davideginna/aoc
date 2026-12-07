"""2017 Day 1: Inverse Captcha - somma delle cifre uguali a quella successiva (lista circolare)."""
from aoc import read_input


def parse(text):
    return [int(ch) for ch in text.strip()]


def sum_matching(digits, offset):
    """Somma le cifre uguali a quella che si trova `offset` posizioni più avanti (circolare)."""
    count = len(digits)
    return sum(d for i, d in enumerate(digits) if d == digits[(i + offset) % count])


def part1(digits):
    return sum_matching(digits, 1)


def part2(digits):
    return sum_matching(digits, len(digits) // 2)


if __name__ == "__main__":
    assert part1(parse("1122")) == 3
    assert part1(parse("1111")) == 4
    assert part1(parse("1234")) == 0
    assert part1(parse("91212129")) == 9
    assert part2(parse("1212")) == 6
    assert part2(parse("1221")) == 0
    assert part2(parse("123425")) == 4
    assert part2(parse("123123")) == 12
    assert part2(parse("12131415")) == 4
    data = parse(read_input(1, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
