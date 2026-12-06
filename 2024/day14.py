"""2024 Day 14: Restroom Redoubt - robot che si muovono su un toro.

Parte 2: il testo non definisce formalmente l'"albero di Natale" e non fornisce un
esempio. Criterio usato: il primo istante in cui nessuna cella è occupata da più di
un robot. È un'ipotesi sull'input reale (l'immagine è stata generata partendo da
posizioni tutte distinte), verificata stampando la griglia in quell'istante: mostra
un albero incorniciato. Le posizioni si ripetono con periodo WIDTH * HEIGHT, quindi
basta cercare in quell'intervallo.
"""
import re

from aoc import read_input

EXAMPLE = """p=0,4 v=3,-3
p=6,3 v=-1,-3
p=10,3 v=-1,2
p=2,0 v=2,-1
p=0,0 v=1,3
p=3,0 v=-2,-2
p=7,6 v=-1,-3
p=3,0 v=-1,-2
p=9,3 v=2,3
p=7,3 v=-1,2
p=2,4 v=2,-3
p=9,5 v=-3,-3
"""

WIDTH, HEIGHT = 101, 103
EXAMPLE_WIDTH, EXAMPLE_HEIGHT = 11, 7


def parse(text):
    """Una tupla (x, y, vx, vy) per ogni robot."""
    return [tuple(map(int, re.findall(r"-?\d+", line))) for line in text.strip().splitlines()]


def positions_after(robots, seconds, width, height):
    """Posizioni dei robot dopo `seconds` secondi (i bordi si avvolgono)."""
    return [((x + vx * seconds) % width, (y + vy * seconds) % height) for x, y, vx, vy in robots]


def safety_factor(positions, width, height):
    """Prodotto del numero di robot nei quattro quadranti (le linee centrali non contano)."""
    middle_x, middle_y = width // 2, height // 2
    quadrants = [0, 0, 0, 0]
    for x, y in positions:
        if x == middle_x or y == middle_y:
            continue
        quadrants[(x > middle_x) + 2 * (y > middle_y)] += 1
    return quadrants[0] * quadrants[1] * quadrants[2] * quadrants[3]


def part1(robots, width=WIDTH, height=HEIGHT):
    return safety_factor(positions_after(robots, 100, width, height), width, height)



def part2(robots, width=WIDTH, height=HEIGHT):
    for seconds in range(width * height):
        positions = positions_after(robots, seconds, width, height)
        if len(set(positions)) == len(positions):
            return seconds
    return None


def render(positions, width, height):
    """Disegna la griglia: '#' dove c'è almeno un robot (utile per verificare la parte 2)."""
    occupied = set(positions)
    return "\n".join(
        "".join("#" if (x, y) in occupied else "." for x in range(width))
        for y in range(height)
    )


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), EXAMPLE_WIDTH, EXAMPLE_HEIGHT) == 12
    data = parse(read_input(14, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
