"""2021 Day 11: Dumbo Octopus - griglia di polpi che si illuminano a catena."""
from aoc import read_input

EXAMPLE = """5483143223
2745854711
5264556173
6141336146
6357385478
4167524645
2176841721
6882881134
4846848554
5283751526
"""


def parse(text):
    """Mappa {(riga, colonna): energia}."""
    return {
        (r, c): int(ch)
        for r, line in enumerate(text.split())
        for c, ch in enumerate(line)
    }


def neighbors(energy, cell):
    """Le 8 celle adiacenti (diagonali comprese) dentro la griglia."""
    r, c = cell
    for dr in (-1, 0, 1):
        for dc in (-1, 0, 1):
            near = (r + dr, c + dc)
            if near != cell and near in energy:
                yield near


def step(energy):
    """Esegue un passo modificando `energy`; restituisce il numero di lampi."""
    to_flash = []
    for cell in energy:
        energy[cell] += 1
        if energy[cell] > 9:
            to_flash.append(cell)
    flashed = set()
    while to_flash:
        cell = to_flash.pop()
        if cell in flashed:
            continue
        flashed.add(cell)
        for near in neighbors(energy, cell):
            energy[near] += 1
            if energy[near] > 9 and near not in flashed:
                to_flash.append(near)
    for cell in flashed:
        energy[cell] = 0
    return len(flashed)


def part1(energy):
    energy = dict(energy)
    return sum(step(energy) for _ in range(100))


def part2(energy):
    """Primo passo in cui tutti i polpi lampeggiano insieme."""
    energy = dict(energy)
    steps = 1
    while step(energy) != len(energy):
        steps += 1
    return steps


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1656
    assert part2(parse(EXAMPLE)) == 195
    data = parse(read_input(11, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
