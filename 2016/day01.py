"""2016 Day 1: No Time for a Taxicab - camminata su griglia con svolte a destra/sinistra."""
from aoc import read_input

NORTH = (0, 1)


def parse(text):
    """Ogni istruzione è (svolta, passi), es. "R2" -> ("R", 2)."""
    return [(token[0], int(token[1:])) for token in text.replace(",", " ").split()]


def turn(direction, side):
    dx, dy = direction
    return (dy, -dx) if side == "R" else (-dy, dx)


def walk(instructions):
    """Restituisce in ordine tutte le posizioni visitate, un blocco alla volta."""
    x, y = 0, 0
    direction = NORTH
    positions = [(x, y)]
    for side, steps in instructions:
        direction = turn(direction, side)
        for _ in range(steps):
            x, y = x + direction[0], y + direction[1]
            positions.append((x, y))
    return positions


def manhattan(position):
    return abs(position[0]) + abs(position[1])


def part1(instructions):
    return manhattan(walk(instructions)[-1])


def part2(instructions):
    """Prima posizione visitata due volte (contando ogni blocco attraversato)."""
    seen = set()
    for position in walk(instructions):
        if position in seen:
            return manhattan(position)
        seen.add(position)


if __name__ == "__main__":
    assert part1(parse("R2, L3")) == 5
    assert part1(parse("R2, R2, R2")) == 2
    assert part1(parse("R5, L5, R5, R3")) == 12
    assert part2(parse("R8, R4, R4, R8")) == 4
    data = parse(read_input(1, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
