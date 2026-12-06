"""2022 Day 14: Regolith Reservoir - sabbia che cade in una caverna di roccia."""
from aoc import read_input

EXAMPLE = "498,4 -> 498,6 -> 496,6\n503,4 -> 502,4 -> 502,9 -> 494,9\n"

SOURCE = (500, 0)


def parse(text):
    """Insieme delle celle di roccia (x, y), y cresce verso il basso."""
    rocks = set()
    for line in text.strip().splitlines():
        points = [tuple(map(int, p.split(","))) for p in line.split(" -> ")]
        for (x1, y1), (x2, y2) in zip(points, points[1:]):
            for x in range(min(x1, x2), max(x1, x2) + 1):
                for y in range(min(y1, y2), max(y1, y2) + 1):
                    rocks.add((x, y))
    return rocks


def drop_grain(blocked, lowest_rock):
    """Fa cadere un granello dalla sorgente e restituisce dove si ferma.
    Il pavimento è a y = lowest_rock + 2, quindi un granello si ferma al più a
    y = lowest_rock + 1: se succede, nella parte 1 vuol dire che sarebbe caduto nel vuoto."""
    x, y = SOURCE
    while y <= lowest_rock:
        for dx in (0, -1, 1):  # giù, giù-sinistra, giù-destra
            if (x + dx, y + 1) not in blocked:
                x, y = x + dx, y + 1
                break
        else:
            return (x, y)
    return (x, y)


def part1(rocks):
    """Senza pavimento: si conta finché un granello non scende sotto l'ultima roccia."""
    blocked = set(rocks)
    lowest_rock = max(y for _, y in rocks)
    grains = 0
    while (rest := drop_grain(blocked, lowest_rock))[1] <= lowest_rock:
        blocked.add(rest)
        grains += 1
    return grains


def part2(rocks):
    """Con il pavimento: si conta finché la sabbia non ostruisce la sorgente."""
    blocked = set(rocks)
    lowest_rock = max(y for _, y in rocks)
    grains = 0
    while SOURCE not in blocked:
        blocked.add(drop_grain(blocked, lowest_rock))
        grains += 1
    return grains


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 24
    assert part2(parse(EXAMPLE)) == 93
    data = parse(read_input(14, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
