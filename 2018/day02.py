"""2018 Day 2: Inventory Management System - checksum e ID di scatole quasi uguali."""
from collections import Counter
from itertools import combinations

from aoc import read_input

EXAMPLE = "abcdef\nbababc\nabbcde\nabcccd\naabcdd\nabcdee\nababab\n"


def parse(text):
    return text.split()


def part1(box_ids):
    """Checksum: (ID con una lettera ripetuta 2 volte) * (ID con una lettera ripetuta 3 volte)."""
    with_two = with_three = 0
    for box_id in box_ids:
        counts = set(Counter(box_id).values())
        with_two += 2 in counts
        with_three += 3 in counts
    return with_two * with_three


def common_letters(a, b):
    return "".join(x for x, y in zip(a, b) if x == y)


def part2(box_ids):
    """Confronta tutte le coppie: cerca i due ID che differiscono in una sola posizione."""
    for a, b in combinations(box_ids, 2):
        common = common_letters(a, b)
        if len(common) == len(a) - 1:
            return common


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 12
    assert part2(parse("abcde\nfghij\nklmno\npqrst\nfguij\naxcye\nwvxyz\n")) == "fgij"
    data = parse(read_input(2, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
