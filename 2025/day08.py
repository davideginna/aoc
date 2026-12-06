"""Day 8: Playground - si collegano le coppie di scatole più vicine (union-find)."""
from itertools import combinations
from math import prod

from aoc import read_input

EXAMPLE = """162,817,812
57,618,57
906,360,560
592,479,940
352,342,300
466,668,158
542,29,236
431,825,988
739,650,466
52,470,668
216,146,977
819,987,18
117,168,530
805,96,715
346,949,466
970,615,88
941,993,340
862,61,35
984,92,344
425,690,689
"""


def parse(text):
    return [tuple(map(int, line.split(","))) for line in text.split()]


def pairs_by_distance(boxes):
    """Tutte le coppie di indici, ordinate per distanza (al quadrato, basta per ordinare)."""
    def squared_distance(pair):
        a, b = boxes[pair[0]], boxes[pair[1]]
        return sum((x - y) ** 2 for x, y in zip(a, b))
    return sorted(combinations(range(len(boxes)), 2), key=squared_distance)


class UnionFind:
    def __init__(self, size):
        self.parent = list(range(size))
        self.size = [1] * size
        self.components = size

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        root_a, root_b = self.find(a), self.find(b)
        if root_a == root_b:
            return False
        if self.size[root_a] < self.size[root_b]:
            root_a, root_b = root_b, root_a
        self.parent[root_b] = root_a
        self.size[root_a] += self.size[root_b]
        self.components -= 1
        return True


def part1(boxes, connections=1000):
    circuits = UnionFind(len(boxes))
    # Anche una coppia già nello stesso circuito conta come "collegamento".
    for a, b in pairs_by_distance(boxes)[:connections]:
        circuits.union(a, b)
    sizes = [circuits.size[i] for i in range(len(boxes)) if circuits.find(i) == i]
    return prod(sorted(sizes, reverse=True)[:3])


def part2(boxes):
    """Collega le coppie in ordine finché resta un solo circuito; restituisce
    il prodotto delle X dell'ultima coppia che li unisce tutti."""
    circuits = UnionFind(len(boxes))
    for a, b in pairs_by_distance(boxes):
        if circuits.union(a, b) and circuits.components == 1:
            return boxes[a][0] * boxes[b][0]
    raise ValueError("le scatole non si uniscono mai in un solo circuito")


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), connections=10) == 40
    assert part2(parse(EXAMPLE)) == 25272
    print("part1:", part1(parse(read_input(8, 2025))))
    print("part2:", part2(parse(read_input(8, 2025))))
