"""2024 Day 6: Guard Gallivant - percorso della guardia e ostacoli che creano cicli."""
from aoc import read_input

EXAMPLE = """....#.....
.........#
..........
..#.......
.......#..
..........
.#..^.....
........#.
#.........
......#...
"""

UP = (-1, 0)


def parse(text):
    lines = text.split()
    obstacles = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "#"}
    start = next((r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "^")
    return obstacles, start, len(lines), len(lines[0])


def walk(obstacles, start, height, width):
    """Simula la guardia (gira a destra davanti a un ostacolo).
    Restituisce (celle visitate, True se esce dalla griglia / False se entra in un ciclo)."""
    position, direction = start, UP
    seen_states = set()
    while True:
        if (position, direction) in seen_states:
            return {p for p, _ in seen_states}, False
        seen_states.add((position, direction))
        ahead = (position[0] + direction[0], position[1] + direction[1])
        if not (0 <= ahead[0] < height and 0 <= ahead[1] < width):
            return {p for p, _ in seen_states}, True
        if ahead in obstacles:
            direction = (direction[1], -direction[0])  # rotazione a destra
        else:
            position = ahead


def part1(data):
    visited, _ = walk(*data)
    return len(visited)


def part2(data):
    """Un nuovo ostacolo può influire solo se è sul percorso originale."""
    obstacles, start, height, width = data
    visited, _ = walk(*data)
    return sum(
        not walk(obstacles | {cell}, start, height, width)[1]
        for cell in visited if cell != start
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 41
    assert part2(parse(EXAMPLE)) == 6
    data = parse(read_input(6, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
