"""Day 7: Laboratories - fasci di tachioni che scendono e si dividono sugli splitter (^)."""
from aoc import read_input

EXAMPLE = """.......S.......
...............
.......^.......
...............
......^.^......
...............
.....^.^.^.....
...............
....^.^...^....
...............
...^.^...^.^...
...............
..^...^.....^..
...............
.^.^.^.^.^...^.
...............
"""


def parse(text):
    return text.split()


def simulate(grid):
    """Scende riga per riga tenendo, per ogni colonna, quanti percorsi del
    fascio la attraversano. Restituisce (numero di split, percorsi per colonna)."""
    beams = {grid[0].index("S"): 1}
    splits = 0
    for row in grid[1:]:
        next_beams = {}
        for col, paths in beams.items():
            if row[col] == "^":
                splits += 1
                targets = [col - 1, col + 1]
            else:
                targets = [col]
            for target in targets:
                if 0 <= target < len(row):
                    next_beams[target] = next_beams.get(target, 0) + paths
        beams = next_beams
    return splits, beams


def part1(grid):
    splits, _ = simulate(grid)
    return splits


def part2(grid):
    """Numero di timeline = numero di percorsi distinti che escono dal fondo."""
    _, beams = simulate(grid)
    return sum(beams.values())


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 21
    assert part2(parse(EXAMPLE)) == 40
    print("part1:", part1(parse(read_input(7, 2025))))
    print("part2:", part2(parse(read_input(7, 2025))))
