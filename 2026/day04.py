"""2026 Day 4: Perilous Pier

Part 1: for each barcode (colors r/o/y/g/b/v, '?' = unreadable), find the
shortest instruction list that, repeated cyclically, reproduces every known
color; sum those lengths.
Part 2: the lines are one barcode split by stray newlines; join them and find
the shortest instruction list for that single long barcode.
"""

from aoc import read_input

UNKNOWN = "?"


def parse_barcodes(text: str) -> list[str]:
    """One barcode per line; blank lines are ignored."""
    return [line.strip() for line in text.splitlines() if line.strip()]


def fits_period(barcode: str, period: int) -> bool:
    """True if all known colors at positions congruent mod `period` agree.

    Unknown positions ('?') can take any color, so they never conflict.
    """
    for offset in range(period):
        first_known = None
        for color in barcode[offset::period]:
            if color == UNKNOWN:
                continue
            if first_known is None:
                first_known = color
            elif color != first_known:
                return False  # early exit: most wrong periods fail fast
    return True


def min_instructions(barcode: str) -> int:
    # The printer repeats instructions[k % p] at position k, so the answer is the
    # smallest period p consistent with the known colors. p = len(barcode) always
    # works; a fully unknown barcode still needs at least 1 instruction.
    # O(n^2) per barcode, fine for puzzle-sized lines.
    for period in range(1, len(barcode) + 1):
        if fits_period(barcode, period):
            return period
    return 1  # only reached for an empty barcode, which parsing excludes


def part1(barcodes: list[str]) -> int:
    return sum(min_instructions(barcode) for barcode in barcodes)


def part2(barcodes: list[str]) -> int:
    # The lines are really fragments of one barcode: join them with no separator.
    return min_instructions("".join(barcodes))


EXAMPLE = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

EXAMPLE_PART2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


if __name__ == "__main__":
    expected = [3, 2, 5, 4, 1, 1]
    assert [min_instructions(b) for b in parse_barcodes(EXAMPLE)] == expected
    assert part1(parse_barcodes(EXAMPLE)) == 16
    assert part2(parse_barcodes(EXAMPLE_PART2)) == 16
    # rrovbrgogryybvro is the 16-instruction answer given in the puzzle text.
    barcode = "".join(parse_barcodes(EXAMPLE_PART2))
    instructions = "rrovbrgogryybvro"
    for i, color in enumerate(barcode):
        if color != "?":
            assert instructions[i % len(instructions)] == color
    data = parse_barcodes(read_input(4, 2026))
    print("part1:", part1(data))
    print("part2:", part2(data))
