"""2015 Day 17: No Such Thing as Too Much - combinazioni di contenitori che sommano a 150 litri.

I contenitori sono pochi (20), quindi si possono provare tutti i sottoinsiemi (circa un milione),
raggruppati per numero di contenitori usati.
"""
from itertools import combinations

from aoc import read_input

EXAMPLE = "20\n15\n10\n5\n5\n"
LITERS = 150


def parse(text):
    return [int(line) for line in text.split()]


def count_by_size(containers, liters):
    """Restituisce {numero di contenitori: quante combinazioni riempiono esattamente `liters`}.
    Contenitori della stessa capacità contano come distinti."""
    counts = {}
    for size in range(1, len(containers) + 1):
        matching = sum(sum(combo) == liters for combo in combinations(containers, size))
        if matching:
            counts[size] = matching
    return counts


def part1(containers, liters=LITERS):
    return sum(count_by_size(containers, liters).values())


def part2(containers, liters=LITERS):
    """Combinazioni che usano il numero minimo di contenitori."""
    counts = count_by_size(containers, liters)
    return counts[min(counts)]


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), 25) == 4
    assert part2(parse(EXAMPLE), 25) == 3
    data = parse(read_input(17, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
