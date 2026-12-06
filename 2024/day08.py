"""2024 Day 8: Resonant Collinearity - antinodi generati da coppie di antenne con la stessa frequenza."""
from collections import defaultdict
from itertools import permutations
from math import gcd

from aoc import read_input

EXAMPLE = """............
........0...
.....0......
.......0....
....0.......
......A.....
............
............
........A...
.........A..
............
............
"""


def parse(text):
    """Restituisce (antenne raggruppate per frequenza, altezza, larghezza)."""
    lines = text.split()
    antennas = defaultdict(list)
    for r, line in enumerate(lines):
        for c, ch in enumerate(line):
            if ch != ".":
                antennas[ch].append((r, c))
    return antennas, len(lines), len(lines[0])


def part1(data):
    """Per ogni coppia ordinata (a, b) l'antinodo sta oltre b, alla stessa distanza che separa a da b."""
    antennas, height, width = data
    antinodes = set()
    for positions in antennas.values():
        for (r1, c1), (r2, c2) in permutations(positions, 2):
            r, c = 2 * r2 - r1, 2 * c2 - c1
            if 0 <= r < height and 0 <= c < width:
                antinodes.add((r, c))
    return len(antinodes)


def part2(data):
    """Antinodi su tutta la retta per ogni coppia di antenne, comprese le antenne stesse.
    Il passo viene ridotto dividendo per il MCD, così da includere ogni punto della griglia sulla retta."""
    antennas, height, width = data
    antinodes = set()
    for positions in antennas.values():
        for (r1, c1), (r2, c2) in permutations(positions, 2):
            dr, dc = r2 - r1, c2 - c1
            divisor = gcd(dr, dc)
            dr, dc = dr // divisor, dc // divisor
            r, c = r1, c1
            while 0 <= r < height and 0 <= c < width:
                antinodes.add((r, c))
                r, c = r + dr, c + dc
    return len(antinodes)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 14
    assert part2(parse(EXAMPLE)) == 34
    data = parse(read_input(8, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
