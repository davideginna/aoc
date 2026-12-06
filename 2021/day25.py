"""2021 Day 25: Sea Cucumber - due mandrie che si muovono a turno su una griglia toroidale."""
from aoc import read_input

EXAMPLE = """v...>>.vv>
.vv>>.vv..
>>.>v>...v
>>v>>.>.v.
v>v.vv.v..
>.>>..v...
.vv..>.>v.
v.v..>>v.v
....v..v.>
"""


def parse(text):
    lines = text.split()
    east = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == ">"}
    south = {(r, c) for r, line in enumerate(lines) for c, ch in enumerate(line) if ch == "v"}
    return east, south, len(lines), len(lines[0])


def move_herd(herd, other_herd, step):
    """Sposta contemporaneamente tutta la mandria di un passo (step = funzione cella -> cella successiva).
    Restituisce (nuova mandria, numero di cetrioli che si sono mossi)."""
    occupied = herd | other_herd
    new_herd = set()
    moved = 0
    for cell in herd:
        target = step(cell)
        if target in occupied:
            new_herd.add(cell)
        else:
            new_herd.add(target)
            moved += 1
    return new_herd, moved


def part1(data):
    east, south, height, width = data
    steps = 0
    while True:
        steps += 1
        east, moved_east = move_herd(east, south, lambda cell: (cell[0], (cell[1] + 1) % width))
        south, moved_south = move_herd(south, east, lambda cell: ((cell[0] + 1) % height, cell[1]))
        if moved_east == 0 and moved_south == 0:
            return steps


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 58
    data = parse(read_input(25, 2021))
    print("part1:", part1(data))
