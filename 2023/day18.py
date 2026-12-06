"""2023 Day 18: Lavaduct Lagoon - area di un poligono scavato lungo una griglia.

Il volume scavato è il numero di celle interne più quelle del bordo. Con la
formula di Gauss (shoelace) si ottiene l'area A del poligono che passa per i
centri delle celle; per il teorema di Pick le celle interne sono
I = A - B/2 + 1, dove B è il numero di celle del bordo. Il totale è quindi
I + B = A + B/2 + 1. Non serve disegnare la griglia, quindi funziona anche con
le distanze enormi della parte 2.
"""
from aoc import read_input

EXAMPLE = """R 6 (#70c710)
D 5 (#0dc571)
L 2 (#5713f0)
D 2 (#d2c081)
R 2 (#59c680)
D 2 (#411b91)
L 5 (#8ceee2)
U 2 (#caa173)
L 1 (#1b58a2)
U 2 (#caa171)
R 2 (#7807d2)
U 3 (#a77fa3)
L 2 (#015232)
U 2 (#7a21e3)
"""

DIRECTIONS = {"R": (0, 1), "D": (1, 0), "L": (0, -1), "U": (-1, 0)}


def parse(text):
    """Restituisce una lista di (direzione, distanza, colore esadecimale)."""
    plan = []
    for line in text.strip().splitlines():
        direction, distance, color = line.split()
        plan.append((direction, int(distance), color.strip("(#)")))
    return plan


def lagoon_volume(moves):
    """Celle scavate dato un elenco di (direzione, distanza) che chiude un anello."""
    row, col = 0, 0
    twice_area = 0
    boundary = 0
    for direction, distance in moves:
        d_row, d_col = DIRECTIONS[direction]
        next_row, next_col = row + d_row * distance, col + d_col * distance
        twice_area += col * next_row - next_col * row
        boundary += distance
        row, col = next_row, next_col
    return abs(twice_area) // 2 + boundary // 2 + 1


def decode_color(color):
    """Parte 2: le prime 5 cifre esadecimali sono la distanza, l'ultima la direzione."""
    return "RDLU"[int(color[5])], int(color[:5], 16)


def part1(plan):
    return lagoon_volume((direction, distance) for direction, distance, _ in plan)


def part2(plan):
    return lagoon_volume(decode_color(color) for _, _, color in plan)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 62
    assert part2(parse(EXAMPLE)) == 952408144115
    data = parse(read_input(18, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
