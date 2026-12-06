"""2019 Day 3: Crossed Wires - incroci di due fili sulla griglia.

Ogni filo viene espanso cella per cella in un dizionario {cella: passi al primo passaggio};
gli incroci sono le celle comuni ai due dizionari (l'origine non è inclusa).
"""
from aoc import read_input

EXAMPLES = [
    ("R8,U5,L5,D3\nU7,R6,D4,L4\n", 6, 30),
    ("R75,D30,R83,U83,L12,D49,R71,U7,L72\nU62,R66,U55,R34,D71,R55,D58,R83\n", 159, 610),
    ("R98,U47,R26,D63,R33,U87,L62,D20,R33,U53,R51\nU98,R91,D20,R16,D67,R40,U7,R15,U6,R7\n", 135, 410),
]

DIRECTIONS = {"R": (1, 0), "L": (-1, 0), "U": (0, 1), "D": (0, -1)}


def parse(text):
    return [line.split(",") for line in text.split()]


def trace(wire):
    """Restituisce {cella: numero di passi con cui il filo la raggiunge la prima volta}."""
    steps_to_cell = {}
    x, y, steps = 0, 0, 0
    for move in wire:
        dx, dy = DIRECTIONS[move[0]]
        for _ in range(int(move[1:])):
            x, y, steps = x + dx, y + dy, steps + 1
            steps_to_cell.setdefault((x, y), steps)
    return steps_to_cell


def part1(wires):
    first, second = trace(wires[0]), trace(wires[1])
    return min(abs(x) + abs(y) for x, y in first.keys() & second.keys())


def part2(wires):
    first, second = trace(wires[0]), trace(wires[1])
    return min(first[cell] + second[cell] for cell in first.keys() & second.keys())


if __name__ == "__main__":
    for example, expected1, expected2 in EXAMPLES:
        assert part1(parse(example)) == expected1
        assert part2(parse(example)) == expected2
    data = parse(read_input(3, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
