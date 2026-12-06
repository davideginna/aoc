import unittest

from solution import parse_buttons, part1, part2, press, reachable_values

EXAMPLE = """\
[9] [*9] [/2] [1->9] [oct] [bksp]
"""


class TestDay05(unittest.TestCase):
    def test_press_examples_from_puzzle(self):
        self.assertEqual(press(0, "3"), 3)
        self.assertEqual(press(3, "3"), 33)
        self.assertEqual(press(0, "*11"), 0)
        self.assertEqual(press(123, "*11"), 1353)
        self.assertEqual(press(118, "/7"), 16)
        self.assertEqual(press(16, "/7"), 2)
        self.assertEqual(press(101, "1->8"), 808)
        self.assertEqual(press(0, "0->8"), 8)
        self.assertEqual(press(123, "oct"), 173)
        self.assertEqual(press(173, "oct"), 255)
        self.assertEqual(press(26, "bksp"), 2)
        self.assertEqual(press(2, "bksp"), 0)
        self.assertEqual(press(0, "bksp"), 0)

    def test_reachable_values_example(self):
        expected = {0, 1, 2, 4, 5, 8, 9, 11, 13, 36, 40, 49, 81, 89, 99,
                    119, 121, 143, 729, 819, 891, 999}
        self.assertEqual(reachable_values(parse_buttons(EXAMPLE), 3), expected)

    def test_part1_example(self):
        self.assertEqual(part1(parse_buttons(EXAMPLE)), 4268)

    def test_part2_example(self):
        self.assertEqual(part2(parse_buttons(EXAMPLE)), 35332647)


if __name__ == "__main__":
    unittest.main()
