"""Day 4: Printing Department - rotoli (@) accessibili con meno di 4 vicini."""
from aoc import read_input

EXAMPLE = """..@@.@@@@.
@@@.@.@.@@
@@@@@.@.@@
@.@@@@..@.
@@.@@@@.@@
.@@@@@@@.@
.@.@.@.@@@
@.@@@.@@@@
.@@@@@@@@.
@.@.@@@.@.
"""

NEIGHBOR_OFFSETS = [(dr, dc) for dr in (-1, 0, 1) for dc in (-1, 0, 1) if (dr, dc) != (0, 0)]


def parse(text):
    """Restituisce l'insieme delle coordinate (riga, colonna) dei rotoli."""
    return {(r, c) for r, line in enumerate(text.split()) for c, ch in enumerate(line) if ch == "@"}


def count_neighbors(rolls, roll):
    r, c = roll
    return sum((r + dr, c + dc) in rolls for dr, dc in NEIGHBOR_OFFSETS)


def accessible(rolls):
    return {roll for roll in rolls if count_neighbors(rolls, roll) < 4}


def part1(rolls):
    return len(accessible(rolls))


def part2(rolls):
    """Rimuove a ondate i rotoli accessibili finché non ne restano."""
    remaining = set(rolls)
    while removable := accessible(remaining):
        remaining -= removable
    return len(rolls) - len(remaining)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 13
    assert part2(parse(EXAMPLE)) == 43
    print("part1:", part1(parse(read_input(4, 2025))))
    print("part2:", part2(parse(read_input(4, 2025))))
