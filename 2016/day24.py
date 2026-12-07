"""2016 Day 24: Air Duct Spelunking - percorso minimo che tocca tutti i punti numerati.

Due passi:
1. una BFS da ogni punto numerato dà le distanze minime tra tutte le coppie di punti;
2. si provano tutti gli ordini di visita dei punti (sono pochi: 7 oltre lo 0 nell'input,
   quindi 5040 permutazioni) e si tiene il più corto.
"""
from collections import deque
from itertools import permutations

from aoc import read_input

EXAMPLE = """###########
#0.1.....2#
#.#######.#
#4.......3#
###########
"""

WALL = "#"


def parse(text):
    """Restituisce (celle percorribili, {numero: posizione})."""
    open_cells, points = set(), {}
    for r, line in enumerate(text.split()):
        for c, ch in enumerate(line):
            if ch != WALL:
                open_cells.add((r, c))
            if ch.isdigit():
                points[int(ch)] = (r, c)
    return open_cells, points


def distances_from(start, open_cells):
    """Distanza minima da start a ogni cella raggiungibile (BFS)."""
    distance = {start: 0}
    queue = deque([start])
    while queue:
        r, c = queue.popleft()
        for neighbor in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
            if neighbor in open_cells and neighbor not in distance:
                distance[neighbor] = distance[r, c] + 1
                queue.append(neighbor)
    return distance


def pairwise_distances(open_cells, points):
    """{(a, b): distanza} per ogni coppia di punti numerati."""
    result = {}
    for a, position in points.items():
        distance = distances_from(position, open_cells)
        for b, other in points.items():
            result[a, b] = distance[other]
    return result


def shortest_route(data, return_to_start):
    open_cells, points = data
    distance = pairwise_distances(open_cells, points)
    targets = [p for p in points if p != 0]
    best = None
    for order in permutations(targets):
        route = [0, *order, 0] if return_to_start else [0, *order]
        length = sum(distance[a, b] for a, b in zip(route, route[1:]))
        if best is None or length < best:
            best = length
    return best


def part1(data):
    return shortest_route(data, return_to_start=False)


def part2(data):
    return shortest_route(data, return_to_start=True)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 14
    # Il testo non dà la risposta della parte 2 per l'esempio; calcolata a mano:
    # il giro 0 -> 4 -> 3 -> 2 -> 1 -> 0 è lungo 2 + 8 + 2 + 6 + 2 = 20.
    assert part2(parse(EXAMPLE)) == 20
    data = parse(read_input(24, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
