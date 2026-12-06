"""2018 Day 11: Chronal Charge - quadrato di celle con potenza totale massima in una griglia 300x300.

Idea: tabella delle somme prefisse 2D (summed-area table): la somma di un quadrato qualsiasi
si ottiene in O(1) con quattro accessi, quindi provare tutte le dimensioni costa O(300^3).
"""
from aoc import read_input

GRID_SIZE = 300


def parse(text):
    return int(text.strip())


def power_level(x, y, serial):
    rack_id = x + 10
    power = (rack_id * y + serial) * rack_id
    return (power // 100) % 10 - 5


def summed_area_table(serial):
    """sat[y][x] = somma delle celle (i, j) con 1 <= i <= x e 1 <= j <= y (indici 1-based)."""
    sat = [[0] * (GRID_SIZE + 1) for _ in range(GRID_SIZE + 1)]
    for y in range(1, GRID_SIZE + 1):
        for x in range(1, GRID_SIZE + 1):
            sat[y][x] = power_level(x, y, serial) + sat[y - 1][x] + sat[y][x - 1] - sat[y - 1][x - 1]
    return sat


def best_square_of_size(sat, size):
    """Restituisce (potenza, x, y) del miglior quadrato size x size (x, y = angolo in alto a sinistra)."""
    best = None
    for top in range(GRID_SIZE - size + 1):  # top = y - 1
        upper = sat[top]
        lower = sat[top + size]
        # Per ogni x (left = x - 1): lower[left+size] - upper[left+size] - lower[left] + upper[left]
        sums = [
            lower_right - upper_right - lower_left + upper_left
            for lower_right, upper_right, lower_left, upper_left in zip(
                lower[size:], upper[size:], lower, upper
            )
        ]
        row_best = max(sums)
        if best is None or row_best > best[0]:
            best = (row_best, sums.index(row_best) + 1, top + 1)
    return best


def part1(serial):
    _, x, y = best_square_of_size(summed_area_table(serial), 3)
    return f"{x},{y}"


def part2(serial):
    sat = summed_area_table(serial)
    best_power, best_id = None, None
    for size in range(1, GRID_SIZE + 1):
        power, x, y = best_square_of_size(sat, size)
        if best_power is None or power > best_power:
            best_power, best_id = power, f"{x},{y},{size}"
    return best_id


if __name__ == "__main__":
    assert power_level(3, 5, 8) == 4
    assert power_level(122, 79, 57) == -5
    assert power_level(217, 196, 39) == 0
    assert power_level(101, 153, 71) == 4
    assert part1(18) == "33,45"
    assert part1(42) == "21,61"
    assert part2(18) == "90,269,16"
    assert part2(42) == "232,251,12"
    data = parse(read_input(11, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
