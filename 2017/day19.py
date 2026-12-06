"""2017 Day 19: A Series of Tubes - seguire un percorso nella griglia raccogliendo lettere."""
from aoc import read_input

EXAMPLE = """     |
     |  +--+
     A  |  C
 F---|----E|--+
     |  |  |  D
     +B-+  +--+
"""


def parse(text):
    """Griglia come dizionario (riga, colonna) -> carattere, solo celle non vuote."""
    return {
        (r, c): ch
        for r, line in enumerate(text.splitlines())
        for c, ch in enumerate(line)
        if ch != " "
    }


def follow_path(grid):
    """Parte dall'unica cella della prima riga e scende; ai '+' gira verso l'unica
    direzione laterale percorribile. Restituisce (lettere incontrate, passi)."""
    position = next(p for p in grid if p[0] == 0)
    direction = (1, 0)
    letters = []
    steps = 0
    while position in grid:
        cell = grid[position]
        steps += 1
        if cell.isalpha():
            letters.append(cell)
        elif cell == "+":
            # a un incrocio si gira di 90 gradi verso l'unico lato con una cella non vuota
            left = (-direction[1], direction[0])
            right = (direction[1], -direction[0])
            ahead_left = (position[0] + left[0], position[1] + left[1])
            direction = left if ahead_left in grid else right
        position = (position[0] + direction[0], position[1] + direction[1])
    return "".join(letters), steps


def part1(grid):
    return follow_path(grid)[0]


def part2(grid):
    return follow_path(grid)[1]


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "ABCDEF"
    assert part2(parse(EXAMPLE)) == 38
    data = parse(read_input(19, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
