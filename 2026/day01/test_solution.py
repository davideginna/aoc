import unittest

from solution import parse_ids, part1, part2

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


class TestDay01(unittest.TestCase):
    def test_part1_example(self):
        self.assertEqual(part1(parse_ids(EXAMPLE)), 186276)

    def test_part2_example(self):
        self.assertEqual(part2(parse_ids(EXAMPLE)), 193050)


if __name__ == "__main__":
    unittest.main()
