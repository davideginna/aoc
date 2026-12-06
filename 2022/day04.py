"""2022 Day 4: Camp Cleanup - coppie di intervalli di sezioni."""
import re

from aoc import read_input

EXAMPLE = "2-4,6-8\n2-3,4-5\n5-7,7-9\n2-8,3-7\n6-6,4-6\n2-6,4-8\n"


def parse(text):
    """Quadruple (inizio1, fine1, inizio2, fine2), estremi inclusi."""
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]


def one_contains_other(start1, end1, start2, end2):
    return (start1 <= start2 and end2 <= end1) or (start2 <= start1 and end1 <= end2)


def part1(pairs):
    return sum(one_contains_other(*pair) for pair in pairs)


def overlap(start1, end1, start2, end2):
    """Due intervalli chiusi si sovrappongono se ognuno inizia prima della fine dell'altro."""
    return start1 <= end2 and start2 <= end1


def part2(pairs):
    return sum(overlap(*pair) for pair in pairs)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2
    assert part2(parse(EXAMPLE)) == 4
    data = parse(read_input(4, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
