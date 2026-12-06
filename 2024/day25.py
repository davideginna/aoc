"""2024 Day 25: Code Chronicle - coppie serratura/chiave che non si sovrappongono."""
from aoc import read_input

EXAMPLE = """#####
.####
.####
.####
.#.#.
.#...
.....

#####
##.##
.#.##
...##
...#.
...#.
.....

.....
#....
#....
#...#
#.#.#
#.###
#####

.....
.....
#.#..
###..
###.#
###.#
#####

.....
.....
.....
#....
#.#..
#.#.#
#####
"""


def parse(text):
    """Separa gli schemi in serrature (riga superiore piena) e chiavi (riga inferiore piena).
    Ogni schema è rappresentato dall'insieme delle celle '#'."""
    locks, keys = [], []
    for block in text.strip().split("\n\n"):
        rows = block.splitlines()
        filled = {(r, c) for r, row in enumerate(rows) for c, ch in enumerate(row) if ch == "#"}
        (locks if rows[0] == "#####" else keys).append(filled)
    return locks, keys


def part1(data):
    """Una chiave entra in una serratura se nessuna colonna si sovrappone, cioè se non
    condividono alcuna cella '#'."""
    locks, keys = data
    return sum(not (lock & key) for lock in locks for key in keys)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3
    data = parse(read_input(25, 2024))
    print("part1:", part1(data))
