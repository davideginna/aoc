"""2019 Day 24: Planet of Discord - automa cellulare di insetti su una griglia 5x5.

Regole: un insetto muore se non ha esattamente 1 insetto adiacente; una casella vuota si
infesta se ha 1 o 2 insetti adiacenti. Gli insetti sono un insieme di caselle e l'evoluzione
è scritta una volta sola in `step`, a cui si passa la funzione che dà le caselle adiacenti.

Parte 2: griglie ricorsive. Le caselle diventano (livello, riga, colonna); la casella
centrale non esiste perché contiene la griglia del livello + 1, mentre la griglia intera è
la casella centrale del livello - 1. Cambia solo la funzione delle adiacenze.
"""
from collections import Counter

from aoc import read_input

EXAMPLE = """....#
#..#.
#..##
..#..
#....
"""

SIZE = 5


def parse(text):
    """Insieme delle caselle (riga, colonna) con un insetto."""
    return {
        (r, c)
        for r, line in enumerate(text.strip().splitlines())
        for c, ch in enumerate(line)
        if ch == "#"
    }


def flat_neighbours(cell):
    r, c = cell
    candidates = [(r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)]
    return [(nr, nc) for nr, nc in candidates if 0 <= nr < SIZE and 0 <= nc < SIZE]


CENTER = (2, 2)


def recursive_neighbours(cell):
    level, r, c = cell
    result = []
    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if not (0 <= nr < SIZE and 0 <= nc < SIZE):
            # Si esce dalla griglia: casella accanto al centro nel livello esterno.
            result.append((level - 1, CENTER[0] + dr, CENTER[1] + dc))
        elif (nr, nc) == CENTER:
            # Si entra nel centro: il lato della griglia interna rivolto verso di noi.
            if dr == 1:
                result.extend((level + 1, 0, i) for i in range(SIZE))
            elif dr == -1:
                result.extend((level + 1, SIZE - 1, i) for i in range(SIZE))
            elif dc == 1:
                result.extend((level + 1, i, 0) for i in range(SIZE))
            else:
                result.extend((level + 1, i, SIZE - 1) for i in range(SIZE))
        else:
            result.append((level, nr, nc))
    return result


def step(bugs, neighbours):
    """Un minuto di evoluzione. Solo le caselle adiacenti a qualche insetto possono
    contenerne uno al minuto successivo, quindi basta contare i vicini di ogni insetto."""
    adjacent_bugs = Counter(n for bug in bugs for n in neighbours(bug))
    return {
        cell
        for cell, count in adjacent_bugs.items()
        if count == 1 or (count == 2 and cell not in bugs)
    }


def biodiversity(bugs):
    return sum(2 ** (r * SIZE + c) for r, c in bugs)


def part1(bugs):
    """Il numero di stati è finito (2^25): si simula finché uno stato si ripete."""
    seen = set()
    while (state := frozenset(bugs)) not in seen:
        seen.add(state)
        bugs = step(bugs, flat_neighbours)
    return biodiversity(bugs)


def count_recursive_bugs(bugs, minutes):
    recursive_bugs = {(0, r, c) for r, c in bugs if (r, c) != CENTER}
    for _ in range(minutes):
        recursive_bugs = step(recursive_bugs, recursive_neighbours)
    return len(recursive_bugs)


def part2(bugs):
    return count_recursive_bugs(bugs, 200)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2129920
    assert count_recursive_bugs(parse(EXAMPLE), 10) == 99
    data = parse(read_input(24, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
