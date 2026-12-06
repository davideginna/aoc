"""2018 Day 18: Settlers of The North Pole - automa cellulare su una griglia di acri."""
from aoc import read_input

EXAMPLE = """.#.#...|#.
.....#|##|
.|..|...#.
..|#.....#
#.#|||#|#|
...#.||...
.|....|...
||...#|.#|
|.||||..|.
...#.|..|.
"""

OPEN = "."
TREES = "|"
LUMBERYARD = "#"


def parse(text):
    return tuple(text.split())


def neighbours(grid, row, col):
    """Contenuto degli (al massimo) 8 acri adiacenti."""
    return [
        grid[r][c]
        for r in range(max(row - 1, 0), min(row + 2, len(grid)))
        for c in range(max(col - 1, 0), min(col + 2, len(grid[0])))
        if (r, c) != (row, col)
    ]


def next_acre(acre, around):
    if acre == OPEN:
        return TREES if around.count(TREES) >= 3 else OPEN
    if acre == TREES:
        return LUMBERYARD if around.count(LUMBERYARD) >= 3 else TREES
    if LUMBERYARD in around and TREES in around:
        return LUMBERYARD
    return OPEN


def step(grid):
    return tuple(
        "".join(next_acre(acre, neighbours(grid, r, c)) for c, acre in enumerate(line))
        for r, line in enumerate(grid)
    )


def resource_value(grid):
    text = "".join(grid)
    return text.count(TREES) * text.count(LUMBERYARD)


def simulate(grid, minutes):
    for _ in range(minutes):
        grid = step(grid)
    return grid


def value_after(grid, minutes):
    """Valore dopo `minutes` minuti. La griglia prima o poi ripete uno stato già
    visto: da lì in poi evolve in ciclo, quindi si salta direttamente al punto del
    ciclo corrispondente al minuto richiesto."""
    seen = {}  # griglia -> minuto in cui è stata vista
    history = []
    for minute in range(minutes):
        if grid in seen:
            cycle_start = seen[grid]
            cycle_length = minute - cycle_start
            return resource_value(history[cycle_start + (minutes - cycle_start) % cycle_length])
        seen[grid] = minute
        history.append(grid)
        grid = step(grid)
    return resource_value(grid)


def part1(grid):
    return value_after(grid, 10)


def part2(grid):
    return value_after(grid, 1_000_000_000)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1147
    data = parse(read_input(18, 2018))
    # controllo della scorciatoia sul ciclo: deve coincidere con la simulazione diretta
    assert value_after(data, 700) == resource_value(simulate(data, 700))
    print("part1:", part1(data))
    print("part2:", part2(data))
