"""2017 Day 2: Corruption Checksum - checksum di un foglio di calcolo riga per riga."""
from itertools import permutations

from aoc import read_input

EXAMPLE = "5 1 9 5\n7 5 3\n2 4 6 8\n"
EXAMPLE_2 = "5 9 2 8\n9 4 7 3\n3 8 6 5\n"


def parse(text):
    return [list(map(int, line.split())) for line in text.strip().splitlines()]


def part1(rows):
    return sum(max(row) - min(row) for row in rows)


def even_division(row):
    """Quoziente dell'unica coppia di numeri della riga in cui uno divide esattamente l'altro."""
    return next(a // b for a, b in permutations(row, 2) if a % b == 0)


def part2(rows):
    return sum(even_division(row) for row in rows)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 18
    assert part2(parse(EXAMPLE_2)) == 9
    data = parse(read_input(2, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
