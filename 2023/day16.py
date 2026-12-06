"""2023 Day 16: The Floor Will Be Lava - raggi di luce tra specchi e splitter."""
from aoc import read_input

DAY = 16
EXAMPLE = r""".|...\....
|.-.\.....
.....|-...
........|.
..........
.........\
..../.\\..
.-.-/..|..
.|....-|.\
..//.|....
"""

NORTH, SOUTH, WEST, EAST = (-1, 0), (1, 0), (0, -1), (0, 1)

# Nuove direzioni del raggio in base al carattere della cella e alla direzione di arrivo.
DEFLECTIONS = {
    "/": {EAST: [NORTH], NORTH: [EAST], WEST: [SOUTH], SOUTH: [WEST]},
    "\\": {EAST: [SOUTH], SOUTH: [EAST], WEST: [NORTH], NORTH: [WEST]},
    "|": {EAST: [NORTH, SOUTH], WEST: [NORTH, SOUTH], NORTH: [NORTH], SOUTH: [SOUTH]},
    "-": {NORTH: [WEST, EAST], SOUTH: [WEST, EAST], WEST: [WEST], EAST: [EAST]},
}


def parse(text):
    return text.split()


def energized_count(grid, start_position, start_direction):
    """Visita (iterativa) degli stati (posizione, direzione) del raggio: ogni stato si
    esplora una sola volta, così i cicli tra specchi non causano loop infiniti."""
    height, width = len(grid), len(grid[0])
    seen_states = set()
    pending = [(start_position, start_direction)]
    while pending:
        state = pending.pop()
        (r, c), direction = state
        if not (0 <= r < height and 0 <= c < width) or state in seen_states:
            continue
        seen_states.add(state)
        tile = grid[r][c]
        new_directions = DEFLECTIONS[tile][direction] if tile in DEFLECTIONS else [direction]
        for dr, dc in new_directions:
            pending.append(((r + dr, c + dc), (dr, dc)))
    return len({position for position, _ in seen_states})


def part1(grid):
    return energized_count(grid, (0, 0), EAST)


def edge_starts(height, width):
    """Tutte le partenze possibili: ogni cella di bordo, diretta verso l'interno."""
    for r in range(height):
        yield (r, 0), EAST
        yield (r, width - 1), WEST
    for c in range(width):
        yield (0, c), SOUTH
        yield (height - 1, c), NORTH


def part2(grid):
    return max(
        energized_count(grid, position, direction)
        for position, direction in edge_starts(len(grid), len(grid[0]))
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 46
    assert part2(parse(EXAMPLE)) == 51
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
