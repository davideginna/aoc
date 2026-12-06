import unittest

from solution import parse_trees, part1, part2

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


class TestDay03(unittest.TestCase):
    def test_part1_small_examples(self):
        for expected, maps in ((1, ONE_SQUARE_EXAMPLES), (2, TWO_SQUARE_EXAMPLES)):
            for text in maps:
                with self.subTest(map=text):
                    self.assertEqual(part1(parse_trees(text)), expected)

    def test_part1_five_squares(self):
        self.assertEqual(part1(parse_trees(FIVE_SQUARE_EXAMPLE)), 5)

    def test_part1_example(self):
        self.assertEqual(part1(parse_trees(EXAMPLE)), 30)

    def test_part2_small_examples(self):
        for expected, maps in (
            (1, PART2_ONE_SQUARE_EXAMPLES),
            (6, PART2_SIX_SQUARE_EXAMPLES),
            (5, [ONE_SQUARE_EXAMPLES[3]]),
        ):
            for text in maps:
                with self.subTest(map=text):
                    self.assertEqual(part2(parse_trees(text)), expected)

    def test_part2_example(self):
        self.assertEqual(part2(parse_trees(PART2_EXAMPLE)), 196)


if __name__ == "__main__":
    unittest.main()
