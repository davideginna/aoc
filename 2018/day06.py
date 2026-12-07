"""2018 Day 6: Chronal Coordinates - aree di Voronoi con distanza di Manhattan."""
from collections import Counter

from aoc import read_input

EXAMPLE = "1, 1\n1, 6\n8, 3\n3, 4\n5, 5\n8, 9\n"


def parse(text):
    return [tuple(map(int, line.split(","))) for line in text.strip().splitlines()]


def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])


def bounding_box(points):
    xs = [x for x, _ in points]
    ys = [y for _, y in points]
    return min(xs), max(xs), min(ys), max(ys)


def closest_point(cell, points):
    """Indice del punto più vicino, oppure None se c'è un pareggio."""
    distances = sorted((manhattan(cell, p), i) for i, p in enumerate(points))
    if len(distances) > 1 and distances[0][0] == distances[1][0]:
        return None
    return distances[0][1]


def part1(points):
    """Un'area che tocca il bordo del rettangolo che contiene tutti i punti si estende
    all'infinito (oltre il bordo il punto più vicino non cambia), quindi va esclusa."""
    min_x, max_x, min_y, max_y = bounding_box(points)
    areas = Counter()
    infinite = set()
    for x in range(min_x, max_x + 1):
        for y in range(min_y, max_y + 1):
            owner = closest_point((x, y), points)
            if owner is None:
                continue
            areas[owner] += 1
            if x in (min_x, max_x) or y in (min_y, max_y):
                infinite.add(owner)
    return max(size for owner, size in areas.items() if owner not in infinite)


def distance_sums(coordinates, start, end):
    """Per ogni valore v in [start, end], somma di |v - c| su tutte le coordinate c."""
    return [sum(abs(v - c) for c in coordinates) for v in range(start, end + 1)]


def part2(points, limit=10000):
    """Conta le celle con somma delle distanze < limit.

    La distanza di Manhattan si separa in componente x e componente y, quindi la somma totale
    è sum_x[x] + sum_y[y]: si calcolano le due liste una volta sola e si contano le coppie.
    La regione può uscire dal rettangolo dei punti al massimo di limit / numero di punti
    (ogni passo fuori dal rettangolo aumenta la somma di quella quantità)."""
    min_x, max_x, min_y, max_y = bounding_box(points)
    margin = limit // len(points) + 1
    sums_x = distance_sums([x for x, _ in points], min_x - margin, max_x + margin)
    sums_y = distance_sums([y for _, y in points], min_y - margin, max_y + margin)
    return sum(1 for sx in sums_x for sy in sums_y if sx + sy < limit)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 17
    assert part2(parse(EXAMPLE), limit=32) == 16
    data = parse(read_input(6, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
