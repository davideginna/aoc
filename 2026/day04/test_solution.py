import unittest

from solution import min_instructions, parse_barcodes, part1, part2

EXAMPLE = """\
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

EXAMPLE_PART2 = """\
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""


class TestDay04(unittest.TestCase):
    def test_min_instructions_per_barcode(self):
        expected = [3, 2, 5, 4, 1, 1]
        self.assertEqual([min_instructions(b) for b in parse_barcodes(EXAMPLE)], expected)

    def test_part1_example(self):
        self.assertEqual(part1(parse_barcodes(EXAMPLE)), 16)

    def test_part2_example(self):
        self.assertEqual(part2(parse_barcodes(EXAMPLE_PART2)), 16)

    def test_part2_answer_reproduces_known_colors(self):
        # rrovbrgogryybvro is the 16-instruction answer given in the puzzle text.
        barcode = "".join(parse_barcodes(EXAMPLE_PART2))
        instructions = "rrovbrgogryybvro"
        for i, color in enumerate(barcode):
            if color != "?":
                self.assertEqual(instructions[i % len(instructions)], color)


if __name__ == "__main__":
    unittest.main()
