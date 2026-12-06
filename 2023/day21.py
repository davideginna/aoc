"""2023 Day 21: Step Counter - celle raggiungibili con esattamente N passi.

Una cella è raggiungibile in esattamente N passi se la sua distanza minima d
(BFS) è <= N e ha la stessa parità di N: si può sempre "perdere" due passi
andando avanti e indietro.

Parte 2 (dipende dalla struttura dell'input reale, non garantita dal testo):
la mappa è un quadrato 131x131 con S esattamente al centro (65, 65), e la riga
e la colonna di S, così come il bordo, sono prive di rocce. Inoltre
26501365 = 65 + 131 * 202300: il numero di passi porta esattamente al bordo di
una copia della mappa. Con queste proprietà la regione raggiungibile cresce
come un "rombo" di copie della mappa e il conteggio per N = 65 + 131 * k è un
polinomio di secondo grado in k. Si calcola quindi con la BFS sulla mappa
infinita per k = 0, 1, 2, si ricava il polinomio (differenze finite) e lo si
valuta in k = 202300. Il codice verifica le ipotesi sulla mappa e controlla la
previsione del polinomio anche per k = 3 prima di usarlo.
Sull'esempio questa scorciatoia non vale (la riga di S contiene rocce), quindi
lì si verifica solo la BFS sulla mappa infinita con i valori del testo.
"""
from collections import deque

from aoc import read_input

EXAMPLE = """...........
.....###.#.
.###.##..#.
..#.#...#..
....#.#....
.##..S####.
.##..#...#.
.......##..
.##.#.####.
.##..##.##.
...........
"""


def parse(text):
    lines = text.split()
    rocks = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "#"}
    start = next((r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "S")
    return rocks, start, len(lines), len(lines[0])


def count_reachable(garden, steps, infinite=False):
    """Celle raggiungibili in esattamente 'steps' passi.
    Con infinite=True la mappa si ripete all'infinito in tutte le direzioni."""
    rocks, start, height, width = garden
    distance = {start: 0}
    queue = deque([start])
    while queue:
        row, col = queue.popleft()
        if distance[(row, col)] == steps:
            continue
        for r, c in ((row + 1, col), (row - 1, col), (row, col + 1), (row, col - 1)):
            if (r, c) in distance:
                continue
            if infinite:
                if (r % height, c % width) in rocks:
                    continue
            elif not (0 <= r < height and 0 <= c < width) or (r, c) in rocks:
                continue
            distance[(r, c)] = distance[(row, col)] + 1
            queue.append((r, c))
    return sum(1 for d in distance.values() if d % 2 == steps % 2)


def part1(garden, steps=64):
    return count_reachable(garden, steps)


def quadratic_through(y0, y1, y2):
    """Polinomio di secondo grado p con p(0)=y0, p(1)=y1, p(2)=y2 (differenze finite)."""
    first_diff = y1 - y0
    second_diff = y2 - 2 * y1 + y0
    return lambda k: y0 + first_diff * k + second_diff * k * (k - 1) // 2


def check_input_shape(garden):
    """Verifica le proprietà dell'input reale su cui si basa la parte 2."""
    rocks, (start_row, start_col), height, width = garden
    assert height == width and start_row == start_col == height // 2, "S non è al centro"
    free_lines = [(start_row, c) for c in range(width)] + [(r, start_col) for r in range(height)]
    border = [(0, c) for c in range(width)] + [(height - 1, c) for c in range(width)]
    border += [(r, 0) for r in range(height)] + [(r, width - 1) for r in range(height)]
    assert not rocks.intersection(free_lines + border), "riga/colonna di S o bordo con rocce"


def part2(garden, steps=26501365):
    check_input_shape(garden)
    size = garden[2]
    offset = size // 2
    assert (steps - offset) % size == 0
    samples = [count_reachable(garden, offset + size * k, infinite=True) for k in range(4)]
    polynomial = quadratic_through(*samples[:3])
    assert polynomial(3) == samples[3], "la crescita non è quadratica"
    return polynomial((steps - offset) // size)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), 6) == 16
    for example_steps, expected in [(6, 16), (10, 50), (50, 1594), (100, 6536), (500, 167004)]:
        assert count_reachable(parse(EXAMPLE), example_steps, infinite=True) == expected
    data = parse(read_input(21, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
