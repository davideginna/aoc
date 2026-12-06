"""2022 Day 18: Boiling Boulders - superficie di una goccia di lava fatta di cubetti."""
from collections import deque

from aoc import read_input

EXAMPLE = """2,2,2
1,2,2
3,2,2
2,1,2
2,3,2
2,2,1
2,2,3
2,2,4
2,2,6
1,2,5
3,2,5
2,1,5
2,3,5
"""

DIRECTIONS = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]


def parse(text):
    return {tuple(map(int, line.split(","))) for line in text.strip().splitlines()}


def neighbours(cube):
    x, y, z = cube
    return [(x + dx, y + dy, z + dz) for dx, dy, dz in DIRECTIONS]


def part1(cubes):
    """Conta le facce che non toccano un altro cubetto."""
    return sum(neighbour not in cubes for cube in cubes for neighbour in neighbours(cube))


def outside_air(cubes):
    """Flood fill dell'aria esterna dentro un box che contiene la goccia con un margine di 1."""
    low = min(min(cube) for cube in cubes) - 1
    high = max(max(cube) for cube in cubes) + 1
    start = (low, low, low)
    reached = {start}
    queue = deque([start])
    while queue:
        for neighbour in neighbours(queue.popleft()):
            if neighbour in reached or neighbour in cubes:
                continue
            if all(low <= coordinate <= high for coordinate in neighbour):
                reached.add(neighbour)
                queue.append(neighbour)
    return reached


def part2(cubes):
    """Conta solo le facce raggiungibili dall'aria esterna."""
    air = outside_air(cubes)
    return sum(neighbour in air for cube in cubes for neighbour in neighbours(cube))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 64
    assert part2(parse(EXAMPLE)) == 58
    data = parse(read_input(18, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
