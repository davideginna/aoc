"""2021 Day 5: Hydrothermal Venture - punti coperti da almeno due segmenti."""
import re
from collections import Counter

from aoc import read_input

EXAMPLE = """0,9 -> 5,9
8,0 -> 0,8
9,4 -> 3,4
2,2 -> 2,1
7,0 -> 7,4
6,4 -> 2,0
0,9 -> 2,9
3,4 -> 1,4
0,0 -> 8,8
5,5 -> 8,2
"""


def parse(text):
    return [tuple(map(int, re.findall(r"\d+", line))) for line in text.strip().splitlines()]


def sign(value):
    return (value > 0) - (value < 0)


def points_on_segment(x1, y1, x2, y2):
    """Punti del segmento: il testo garantisce linee orizzontali, verticali o a 45 gradi."""
    step_x, step_y = sign(x2 - x1), sign(y2 - y1)
    length = max(abs(x2 - x1), abs(y2 - y1))
    return [(x1 + i * step_x, y1 + i * step_y) for i in range(length + 1)]


def count_overlaps(segments, include_diagonals):
    coverage = Counter()
    for x1, y1, x2, y2 in segments:
        is_diagonal = x1 != x2 and y1 != y2
        if is_diagonal and not include_diagonals:
            continue
        coverage.update(points_on_segment(x1, y1, x2, y2))
    return sum(count >= 2 for count in coverage.values())


def part1(segments):
    return count_overlaps(segments, include_diagonals=False)


def part2(segments):
    return count_overlaps(segments, include_diagonals=True)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    assert part2(parse(EXAMPLE)) == 12
    data = parse(read_input(5, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
