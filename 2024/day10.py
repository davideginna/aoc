"""2024 Day 10: Hoof It - sentieri in salita da altezza 0 a 9 su una mappa topografica."""
from aoc import read_input

EXAMPLE_RATING_227 = """012345
123456
234567
345678
4.6789
56789.
"""

EXAMPLE = """89010123
78121874
87430965
96549874
45678903
32019012
01329801
10456732
"""

DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


def parse(text):
    """Mappa {(riga, colonna): altezza}; le celle '.' degli esempi sono intransitabili e vengono omesse."""
    return {
        (r, c): int(ch)
        for r, line in enumerate(text.split())
        for c, ch in enumerate(line)
        if ch != "."
    }


def trail_ends(heights, position):
    """Lista delle cime (altezza 9) raggiunte, una voce per ogni sentiero distinto.
    Ogni passo sale esattamente di 1, quindi i percorsi non possono ciclare."""
    if heights[position] == 9:
        return [position]
    r, c = position
    ends = []
    for dr, dc in DIRECTIONS:
        neighbour = (r + dr, c + dc)
        if heights.get(neighbour) == heights[position] + 1:
            ends.extend(trail_ends(heights, neighbour))
    return ends


def trailheads(heights):
    return [position for position, height in heights.items() if height == 0]


def part1(heights):
    """Punteggio di un inizio sentiero: numero di cime distinte raggiungibili."""
    return sum(len(set(trail_ends(heights, start))) for start in trailheads(heights))


def part2(heights):
    """Valutazione di un inizio sentiero: numero di sentieri distinti (una voce per sentiero in trail_ends)."""
    return sum(len(trail_ends(heights, start)) for start in trailheads(heights))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 36
    assert part2(parse(EXAMPLE_RATING_227)) == 227
    assert part2(parse(EXAMPLE)) == 81
    data = parse(read_input(10, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
