"""2023 Day 11: Cosmic Expansion - distanze tra galassie con righe/colonne vuote espanse."""
from itertools import combinations

from aoc import read_input

DAY = 11
EXAMPLE = """...#......
.......#..
#.........
..........
......#...
.#........
.........#
..........
.......#..
#...#.....
"""


def parse(text):
    lines = text.split()
    return [(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "#"]


def expand(coordinates, factor):
    """Mappa ogni coordinata nella posizione espansa: ogni riga (o colonna) vuota
    precedente vale `factor` invece di 1."""
    occupied = sorted(set(coordinates))
    expanded = {}
    for index, value in enumerate(occupied):
        empty_before = value - index
        expanded[value] = value + empty_before * (factor - 1)
    return [expanded[v] for v in coordinates]


def sum_of_distances(galaxies, factor):
    rows = expand([r for r, _ in galaxies], factor)
    cols = expand([c for _, c in galaxies], factor)
    points = list(zip(rows, cols))
    return sum(abs(r1 - r2) + abs(c1 - c2) for (r1, c1), (r2, c2) in combinations(points, 2))


def part1(galaxies):
    return sum_of_distances(galaxies, 2)


def part2(galaxies):
    return sum_of_distances(galaxies, 1_000_000)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 374
    assert sum_of_distances(parse(EXAMPLE), 10) == 1030
    assert sum_of_distances(parse(EXAMPLE), 100) == 8410
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
