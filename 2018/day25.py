"""2018 Day 25: Four-Dimensional Adventure - contare le costellazioni di punti in 4D.

Due punti sono collegati se la loro distanza di Manhattan è al massimo 3; una
costellazione è una componente connessa. Con ~1000 punti basta confrontare tutte
le coppie (O(n^2)) e unire le componenti con una union-find.
"""
from aoc import read_input

EXAMPLES = [
    (" 0,0,0,0\n 3,0,0,0\n 0,3,0,0\n 0,0,3,0\n 0,0,0,3\n 0,0,0,6\n 9,0,0,0\n12,0,0,0\n", 2),
    ("-1,2,2,0\n0,0,2,-2\n0,0,0,-2\n-1,2,0,0\n-2,-2,-2,2\n"
     "3,0,2,-1\n-1,3,2,2\n-1,0,-1,0\n0,2,1,-2\n3,0,0,0\n", 4),
    ("1,-1,0,1\n2,0,-1,0\n3,2,-1,0\n0,0,3,1\n0,0,-1,-1\n"
     "2,3,-2,0\n-2,2,0,0\n2,-2,0,-1\n1,-1,0,-1\n3,2,0,2\n", 3),
    ("1,-1,-1,-2\n-2,-2,0,1\n0,2,1,3\n-2,3,-2,1\n0,2,3,-2\n"
     "-1,-1,1,-2\n0,-2,-1,0\n-2,2,3,-1\n1,2,2,0\n-1,-2,0,-2\n", 8),
]

MAX_LINK_DISTANCE = 3


def parse(text):
    return [tuple(map(int, line.split(","))) for line in text.strip().splitlines()]


def manhattan(p, q):
    return sum(abs(a - b) for a, b in zip(p, q))


def part1(points):
    parent = list(range(len(points)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]  # compressione del cammino
            i = parent[i]
        return i

    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            if manhattan(points[i], points[j]) <= MAX_LINK_DISTANCE:
                parent[find(i)] = find(j)
    return len({find(i) for i in range(len(points))})


if __name__ == "__main__":
    for example, expected in EXAMPLES:
        assert part1(parse(example)) == expected
    data = parse(read_input(25, 2018))
    print("part1:", part1(data))
