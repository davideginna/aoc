"""Advent of Code 2026 - Day 3: Foggy Forest.

Part 1: count the grid-aligned squares whose four corners are all trees (#).
Part 2: same, but squares may be rotated at any angle.

Usage: python3 solution.py [input_file]   (default: input.txt next to this file)
"""

import sys
from pathlib import Path


def parse_trees(text: str) -> set[tuple[int, int]]:
    """Return the (row, col) positions of every tree (#); blank lines are ignored."""
    rows = [line.strip() for line in text.splitlines() if line.strip()]
    return {
        (row, col)
        for row, line in enumerate(rows)
        for col, cell in enumerate(line)
        if cell == "#"
    }


def part1(trees: set[tuple[int, int]]) -> int:
    # Each square is counted once, from its top edge: two trees on the same
    # row at distance `side`, plus the two trees `side` rows below them.
    # Side length 1 counts (a 2x2 block of trees is a square).
    columns_by_row: dict[int, list[int]] = {}
    for row, col in trees:
        columns_by_row.setdefault(row, []).append(col)

    squares = 0
    for row, columns in columns_by_row.items():
        columns.sort()
        for i, left in enumerate(columns):
            for right in columns[i + 1 :]:
                side = right - left
                if (row + side, left) in trees and (row + side, right) in trees:
                    squares += 1
    return squares


def part2(trees: set[tuple[int, int]]) -> int:
    # Every square has four edges; walking them in a fixed rotational order,
    # the edge vectors are v, rot(v), rot(rot(v)), rot(rot(rot(v))), where rot
    # is a 90-degree turn. Exactly one of those four vectors lies in the
    # half-open quadrant d_col > 0, d_row >= 0, so taking only that edge
    # (from `first` to `second`) and building the square on its rot(v) side
    # counts each square exactly once.
    # Brute force over tree pairs: O(trees^2), fine for ~1400 trees.
    squares = 0
    for first in trees:
        for second in trees:
            d_row = second[0] - first[0]
            d_col = second[1] - first[1]
            if d_col <= 0 or d_row < 0:
                continue
            # rot(v): turn (d_row, d_col) by 90 degrees -> (d_col, -d_row).
            third = (second[0] + d_col, second[1] - d_row)
            fourth = (first[0] + d_col, first[1] - d_row)
            if third in trees and fourth in trees:
                squares += 1
    return squares


def main() -> None:
    default_input = Path(__file__).with_name("input.txt")
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_input
    trees = parse_trees(input_path.read_text())
    print("Part 1:", part1(trees))
    print("Part 2:", part2(trees))


if __name__ == "__main__":
    main()
