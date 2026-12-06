"""2018 Day 3: No Matter How You Slice It - rettangoli di stoffa sovrapposti."""
import re
from collections import Counter

from aoc import read_input

EXAMPLE = "#1 @ 1,3: 4x4\n#2 @ 3,1: 4x4\n#3 @ 5,5: 2x2\n"


def parse(text):
    """Ogni richiesta diventa (id, sinistra, alto, larghezza, altezza)."""
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]


def cells(claim):
    _, left, top, width, height = claim
    return ((x, y) for x in range(left, left + width) for y in range(top, top + height))


def count_claims_per_cell(claims):
    return Counter(cell for claim in claims for cell in cells(claim))


def part1(claims):
    return sum(1 for n in count_claims_per_cell(claims).values() if n >= 2)


def part2(claims):
    """L'unica richiesta le cui celle sono tutte rivendicate una sola volta."""
    claims_per_cell = count_claims_per_cell(claims)
    for claim in claims:
        if all(claims_per_cell[cell] == 1 for cell in cells(claim)):
            return claim[0]


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 4
    assert part2(parse(EXAMPLE)) == 3
    data = parse(read_input(3, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
