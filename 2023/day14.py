"""2023 Day 14: Parabolic Reflector Dish - rocce tonde che scivolano sulla piattaforma."""
from aoc import read_input

DAY = 14
EXAMPLE = """O....#....
O.OO#....#
.....##...
OO.#O....O
.O.....O#.
O.#..O.#.#
..O..#O..O
.......O..
#....###..
#OO..#....
"""


def parse(text):
    """Griglia come tupla di stringhe (immutabile, quindi usabile come chiave)."""
    return tuple(text.split())


TOTAL_CYCLES = 1_000_000_000


def tilt_row_west(row):
    """Fa scivolare le 'O' verso sinistra: in ogni tratto tra due '#' le rocce tonde
    si accumulano all'inizio del tratto."""
    segments = row.split("#")
    tilted = ["O" * s.count("O") + "." * s.count(".") for s in segments]
    return "#".join(tilted)


def transpose(grid):
    return tuple("".join(column) for column in zip(*grid))


def tilt_north(grid):
    """Inclinare a nord equivale a inclinare a ovest la griglia trasposta."""
    return transpose(tuple(tilt_row_west(row) for row in transpose(grid)))


def tilt_west(grid):
    return tuple(tilt_row_west(row) for row in grid)


def tilt_east(grid):
    """Inclinare a est equivale a inclinare a ovest le righe rovesciate."""
    return tuple(tilt_row_west(row[::-1])[::-1] for row in grid)


def tilt_south(grid):
    return transpose(tilt_east(transpose(grid)))


def spin_cycle(grid):
    return tilt_east(tilt_south(tilt_west(tilt_north(grid))))


def north_load(grid):
    height = len(grid)
    return sum(row.count("O") * (height - r) for r, row in enumerate(grid))


def part1(grid):
    return north_load(tilt_north(grid))


def part2(grid):
    """Simulare un miliardo di cicli è impossibile, ma la configurazione diventa periodica:
    si memorizza a quale ciclo è stata vista ogni griglia e, alla prima ripetizione, si salta
    direttamente alla configurazione equivalente a quella finale."""
    seen_at_cycle = {}
    history = []
    cycle = 0
    while grid not in seen_at_cycle:
        seen_at_cycle[grid] = cycle
        history.append(grid)
        grid = spin_cycle(grid)
        cycle += 1
    loop_start = seen_at_cycle[grid]
    loop_length = cycle - loop_start
    final_index = loop_start + (TOTAL_CYCLES - loop_start) % loop_length
    return north_load(history[final_index])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 136
    assert part2(parse(EXAMPLE)) == 64
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
