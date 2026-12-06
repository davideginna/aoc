"""2021 Day 9: Smoke Basin - punti di minimo e bacini su una mappa di altezze."""
from math import prod

from aoc import read_input

EXAMPLE = """2199943210
3987894921
9856789892
8767896789
9899965678
"""


def parse(text):
    """Mappa {(riga, colonna): altezza}."""
    return {
        (r, c): int(ch)
        for r, line in enumerate(text.split())
        for c, ch in enumerate(line)
    }


def neighbors(heights, cell):
    r, c = cell
    for near in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
        if near in heights:
            yield near


def low_points(heights):
    return [
        cell for cell, h in heights.items()
        if all(heights[near] > h for near in neighbors(heights, cell))
    ]


def basin_size(heights, low_point):
    """Visita in profondità a partire dal minimo; le celle di altezza 9 fanno da muro."""
    seen = {low_point}
    stack = [low_point]
    while stack:
        cell = stack.pop()
        for near in neighbors(heights, cell):
            if near not in seen and heights[near] != 9:
                seen.add(near)
                stack.append(near)
    return len(seen)


def part1(heights):
    return sum(heights[cell] + 1 for cell in low_points(heights))


def part2(heights):
    sizes = sorted(basin_size(heights, cell) for cell in low_points(heights))
    return prod(sizes[-3:])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 15
    assert part2(parse(EXAMPLE)) == 1134
    data = parse(read_input(9, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
