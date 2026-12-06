"""Advent of Code 2026 - Day 1: Dusty Shed.

Part 1: multiply together the three IDs that appear most often in the input.
Part 2: multiply together the three IDs that appear least often in the input.

Usage: python3 solution.py [input_file]   (default: input.txt next to this file)
"""

import sys
from collections import Counter
from math import prod
from pathlib import Path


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


def main() -> None:
    default_input = Path(__file__).with_name("input.txt")
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_input
    ids = parse_ids(input_path.read_text())
    print("Part 1:", part1(ids))
    print("Part 2:", part2(ids))


if __name__ == "__main__":
    main()
