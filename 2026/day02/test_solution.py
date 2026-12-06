import unittest

from solution import parse_program, part1, part2


class TestDay02(unittest.TestCase):
    def test_part1_examples(self):
        examples = {
            "obbvb": 16,
            "roygbv": 11,
            "vbgyor": 30,
            "vvvvvv": 35,
        }
        for program, expected in examples.items():
            with self.subTest(program=program):
                self.assertEqual(part1(parse_program(program)), expected)

    def test_part2_examples(self):
        examples = {
            "rybryb": 32,
            "vrvbvg": 33,
            "groovyyoyo": 55,
            "roygbvroygbvroygbv": 103,
        }
        for program, expected in examples.items():
            with self.subTest(program=program):
                self.assertEqual(part2(parse_program(program)), expected)


if __name__ == "__main__":
    unittest.main()
