"""2015 Day 18: Like a GIF For Your Yard - gioco della vita di Conway su griglia finita."""
from aoc import read_input

EXAMPLE = """.#.#.#
...##.
#....#
..#...
#.#..#
####..
"""

STEPS = 100


def parse(text):
    """Restituisce (insieme delle luci accese, lato della griglia quadrata)."""
    lines = text.split()
    lights = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "#"}
    return lights, len(lines)


def corners(size):
    last = size - 1
    return {(0, 0), (0, last), (last, 0), (last, last)}


def count_on_neighbors(lights, r, c):
    return sum((r + dr, c + dc) in lights for dr in (-1, 0, 1) for dc in (-1, 0, 1) if dr or dc)


def step(lights, size):
    """Accesa resta accesa con 2 o 3 vicine accese; spenta si accende con esattamente 3."""
    new_lights = set()
    for r in range(size):
        for c in range(size):
            neighbors = count_on_neighbors(lights, r, c)
            if neighbors == 3 or (neighbors == 2 and (r, c) in lights):
                new_lights.add((r, c))
    return new_lights


def animate(lights, size, steps, stuck=frozenset()):
    """`stuck` sono luci bloccate sempre accese."""
    lights = set(lights) | stuck
    for _ in range(steps):
        lights = step(lights, size) | stuck
    return len(lights)


def part1(data, steps=STEPS):
    lights, size = data
    return animate(lights, size, steps)


def part2(data, steps=STEPS):
    """I quattro angoli sono sempre accesi."""
    lights, size = data
    return animate(lights, size, steps, stuck=corners(size))


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), 4) == 4
    assert part2(parse(EXAMPLE), 5) == 17
    data = parse(read_input(18, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
