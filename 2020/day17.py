"""2020 Day 17: Conway Cubes - automa cellulare di Conway in 3 e 4 dimensioni."""
from collections import Counter
from itertools import product

from aoc import read_input

EXAMPLE = ".#.\n..#\n###\n"

CYCLES = 6


def parse(text):
    """Coordinate (x, y) dei cubi attivi nello strato iniziale."""
    return {
        (x, y)
        for y, line in enumerate(text.split())
        for x, ch in enumerate(line)
        if ch == "#"
    }


def neighbor_offsets(dimensions):
    return [d for d in product((-1, 0, 1), repeat=dimensions) if any(d)]


def step(active, offsets):
    """Un ciclo: conta i vicini attivi solo attorno alle celle attive (griglia infinita e sparsa)."""
    neighbor_counts = Counter(
        tuple(c + d for c, d in zip(cell, offset)) for cell in active for offset in offsets
    )
    return {
        cell
        for cell, count in neighbor_counts.items()
        if count == 3 or (count == 2 and cell in active)
    }


def simulate(initial_slice, dimensions):
    """Porta lo strato 2D iniziale in `dimensions` dimensioni e simula CYCLES cicli."""
    padding = (0,) * (dimensions - 2)
    active = {cell + padding for cell in initial_slice}
    offsets = neighbor_offsets(dimensions)
    for _ in range(CYCLES):
        active = step(active, offsets)
    return len(active)


def part1(initial_slice):
    return simulate(initial_slice, 3)


def part2(initial_slice):
    return simulate(initial_slice, 4)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 112
    assert part2(parse(EXAMPLE)) == 848
    data = parse(read_input(17, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
