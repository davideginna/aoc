"""2026 Day 1: Dusty Shed

Part 1: multiply together the three IDs that appear most often in the input.
Part 2: multiply together the three IDs that appear least often in the input.
"""
from collections import Counter
from math import prod

from aoc import read_input


def parse_ids(text: str) -> list[int]:
    """One integer ID per line; blank lines are ignored."""
    return [int(line) for line in text.splitlines() if line.strip()]


def part1(ids: list[int]) -> int:
    # Note: if several IDs tie for third place, Counter.most_common keeps the
    # one encountered first. The puzzle implies the top three are unambiguous.
    top_three = [id_ for id_, _count in Counter(ids).most_common(3)]
    return prod(top_three)


def part2(ids: list[int]) -> int:
    # Same tie caveat as part1: the puzzle implies the bottom three are unambiguous.
    ids_by_rarity = sorted(Counter(ids).items(), key=lambda item: item[1])
    bottom_three = [id_ for id_, _count in ids_by_rarity[:3]]
    return prod(bottom_three)


EXAMPLE = """\
57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76
"""


if __name__ == "__main__":
    assert part1(parse_ids(EXAMPLE)) == 186276
    assert part2(parse_ids(EXAMPLE)) == 193050
    data = parse_ids(read_input(1, 2026))
    print("part1:", part1(data))
    print("part2:", part2(data))
