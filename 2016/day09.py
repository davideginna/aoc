"""2016 Day 9: Explosives in Cyberspace - lunghezza di un testo compresso con marcatori (NxR)."""
import re

from aoc import read_input

MARKER = re.compile(r"\((\d+)x(\d+)\)")


def parse(text):
    """Gli spazi bianchi vanno ignorati."""
    return "".join(text.split())


def decompressed_length(data, recursive):
    """Lunghezza del testo decompresso, senza costruirlo.

    Un marcatore (NxR) ripete R volte gli N caratteri successivi. Nella versione 1 quei
    caratteri si contano così come sono; nella versione 2 (recursive=True) possono
    contenere altri marcatori, quindi se ne calcola ricorsivamente la lunghezza.
    """
    length = 0
    position = 0
    while True:
        match = MARKER.search(data, position)
        if match is None:
            return length + len(data) - position
        length += match.start() - position  # testo normale prima del marcatore
        size, repeat = int(match.group(1)), int(match.group(2))
        section = data[match.end():match.end() + size]
        section_length = decompressed_length(section, recursive) if recursive else len(section)
        length += repeat * section_length
        position = match.end() + size


def part1(data):
    return decompressed_length(data, recursive=False)


def part2(data):
    return decompressed_length(data, recursive=True)


if __name__ == "__main__":
    examples = {"ADVENT": 6, "A(1x5)BC": 7, "(3x3)XYZ": 9, "A(2x2)BCD(2x2)EFG": 11,
                "(6x1)(1x3)A": 6, "X(8x2)(3x3)ABCY": 18}
    for example, expected in examples.items():
        assert part1(parse(example)) == expected, example
    examples2 = {"(3x3)XYZ": 9, "X(8x2)(3x3)ABCY": 20, "(27x12)(20x12)(13x14)(7x10)(1x12)A": 241920,
                 "(25x3)(3x3)ABC(2x3)XY(5x2)PQRSTX(18x9)(3x2)TWO(5x7)SEVEN": 445}
    for example, expected in examples2.items():
        assert part2(parse(example)) == expected, example
    data = parse(read_input(9, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
