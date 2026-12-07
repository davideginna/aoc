"""2026 Day 3: Foggy Forest

Part 1: count the grid-aligned squares whose four corners are all trees (#).
Part 2: same, but squares may be rotated at any angle.
"""

from aoc import read_input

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


# The puzzle's small example maps, each with its expected number of squares.
ONE_SQUARE_EXAMPLES = [
    """\
#...#
.....
.....
.....
#...#
""",
    """\
.#..#
.....
.....
.#..#
""",
    """\
.....
.##..
.##..
.....
""",
    """\
#.###
.##.#
##.##
.#.#.
.##.#
""",
]

TWO_SQUARE_EXAMPLES = [
    """\
#..#
.##.
.##.
#..#
""",
    """\
#...#
.....
..#.#
.....
#.#.#
""",
    """\
#...#..
.......
..#...#
.......
#...#..
.......
..#...#
""",
    """\
.##..
.##.#
.....
#.##.
..##.
""",
]

FIVE_SQUARE_EXAMPLE = """\
#.#.#
.....
#.#.#
.....
#.#.#
"""

# The main example: answer 30.
EXAMPLE = """\
#####
#####
#####
#####
#####
"""

# Part 2 examples (rotated squares allowed).
PART2_ONE_SQUARE_EXAMPLES = [
    ONE_SQUARE_EXAMPLES[0],
    """\
.#...
....#
.....
#....
...#.
""",
    """\
..#..
.....
#...#
.....
..#..
""",
    """\
....#..
.......
#......
.......
......#
.......
..#....
""",
]

PART2_SIX_SQUARE_EXAMPLES = [
    """\
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""",
    """\
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
""",
]

# The main Part 2 example: answer 196.
PART2_EXAMPLE = "#######\n" * 7


if __name__ == "__main__":
    for expected, maps in ((1, ONE_SQUARE_EXAMPLES), (2, TWO_SQUARE_EXAMPLES)):
        for text in maps:
            assert part1(parse_trees(text)) == expected
    assert part1(parse_trees(FIVE_SQUARE_EXAMPLE)) == 5
    assert part1(parse_trees(EXAMPLE)) == 30
    for expected, maps in (
        (1, PART2_ONE_SQUARE_EXAMPLES),
        (6, PART2_SIX_SQUARE_EXAMPLES),
        (5, [ONE_SQUARE_EXAMPLES[3]]),
    ):
        for text in maps:
            assert part2(parse_trees(text)) == expected
    assert part2(parse_trees(PART2_EXAMPLE)) == 196
    data = parse_trees(read_input(3, 2026))
    print("part1:", part1(data))
    print("part2:", part2(data))
