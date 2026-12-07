"""2015 Day 9: All in a Single Night - percorsi più corto e più lungo che visitano tutte le città.

Le città sono poche (8), quindi si provano tutte le permutazioni (8! = 40320).
"""
from itertools import permutations

from aoc import read_input

EXAMPLE = """London to Dublin = 464
London to Belfast = 518
Dublin to Belfast = 141
"""


def parse(text):
    """Restituisce un dizionario {(città_a, città_b): distanza} in entrambe le direzioni."""
    distances = {}
    for line in text.strip().splitlines():
        cities, distance = line.split(" = ")
        a, b = cities.split(" to ")
        distances[a, b] = distances[b, a] = int(distance)
    return distances


def route_lengths(distances):
    """Lunghezza di ogni percorso possibile che tocca tutte le città una volta."""
    cities = {a for a, _ in distances}
    for route in permutations(cities):
        yield sum(distances[a, b] for a, b in zip(route, route[1:]))


def part1(distances):
    return min(route_lengths(distances))


def part2(distances):
    return max(route_lengths(distances))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 605
    assert part2(parse(EXAMPLE)) == 982
    data = parse(read_input(9, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
