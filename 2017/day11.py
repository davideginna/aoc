"""2017 Day 11: Hex Ed - distanze su una griglia esagonale.

Si usano coordinate cubiche (x, y, z con x + y + z = 0): la distanza dall'origine
è il massimo dei valori assoluti delle tre coordinate."""
from aoc import read_input

STEPS = {
    "n": (0, 1, -1),
    "ne": (1, 0, -1),
    "se": (1, -1, 0),
    "s": (0, -1, 1),
    "sw": (-1, 0, 1),
    "nw": (-1, 1, 0),
}


def distance(cube):
    return max(abs(coordinate) for coordinate in cube)


def walk(path):
    """Restituisce le distanze dall'origine dopo ogni passo."""
    x = y = z = 0
    distances = []
    for step in path.split(","):
        dx, dy, dz = STEPS[step]
        x, y, z = x + dx, y + dy, z + dz
        distances.append(distance((x, y, z)))
    return distances


def part1(path):
    return walk(path)[-1]


def part2(path):
    return max(walk(path))


if __name__ == "__main__":
    assert part1("ne,ne,ne") == 3
    assert part1("ne,ne,sw,sw") == 0
    assert part1("ne,ne,s,s") == 2
    assert part1("se,sw,se,sw,sw") == 3
    assert part2("ne,ne,sw,sw") == 2
    data = read_input(11, 2017).strip()
    print("part1:", part1(data))
    print("part2:", part2(data))
