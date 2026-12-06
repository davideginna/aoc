"""2023 Day 13: Point of Incidence - assi di riflessione in griglie di cenere e rocce.

Parte 2: con esattamente una "macchia" da correggere, il nuovo asse è quello per cui le parti
riflesse differiscono in esattamente un carattere (il vecchio asse ha 0 differenze, quindi
viene escluso automaticamente)."""
from aoc import read_input

DAY = 13
EXAMPLE = """#.##..##.
..#.##.#.
##......#
##......#
..#.##.#.
..##..##.
#.#.##.#.

#...##..#
#....#..#
..##..###
#####.##.
#####.##.
..##..###
#....#..#
"""


def parse(text):
    return [block.split() for block in text.strip().split("\n\n")]


def count_differences(row_a, row_b):
    return sum(a != b for a, b in zip(row_a, row_b))


def horizontal_mirror(pattern, wanted_differences):
    """Restituisce il numero di righe sopra l'asse orizzontale per cui le righe riflesse
    differiscono in esattamente `wanted_differences` caratteri in totale (0 se non esiste)."""
    for rows_above in range(1, len(pattern)):
        above = pattern[:rows_above][::-1]
        below = pattern[rows_above:]
        differences = sum(count_differences(a, b) for a, b in zip(above, below))
        if differences == wanted_differences:
            return rows_above
    return 0


def transpose(pattern):
    return ["".join(column) for column in zip(*pattern)]


def summarize(patterns, wanted_differences):
    """Colonne a sinistra dell'asse verticale + 100 * righe sopra l'asse orizzontale."""
    total = 0
    for pattern in patterns:
        total += 100 * horizontal_mirror(pattern, wanted_differences)
        total += horizontal_mirror(transpose(pattern), wanted_differences)
    return total


def part1(patterns):
    return summarize(patterns, 0)


def part2(patterns):
    return summarize(patterns, 1)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 405
    assert part2(parse(EXAMPLE)) == 400
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
