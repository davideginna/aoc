"""2015 Day 6: Probably a Fire Hazard - griglia 1000x1000 di luci accese/spente."""
import re

from aoc import read_input

SIZE = 1000
INSTRUCTION = re.compile(r"(turn on|turn off|toggle) (\d+),(\d+) through (\d+),(\d+)")
# Tabella per bytes.translate che scambia 0 e 1 (usata per "toggle").
TOGGLE_TABLE = bytes([1, 0]) + bytes(range(2, 256))


def parse(text):
    """Lista di (azione, x1, y1, x2, y2), estremi inclusi."""
    instructions = []
    for action, *coords in INSTRUCTION.findall(text):
        instructions.append((action, *map(int, coords)))
    return instructions


def part1(instructions):
    """Ogni riga è un bytearray di 0/1: le operazioni si fanno su intere fette,
    molto più veloci di un ciclo cella per cella."""
    grid = [bytearray(SIZE) for _ in range(SIZE)]
    for action, x1, y1, x2, y2 in instructions:
        width = x2 - x1 + 1
        for row in grid[y1:y2 + 1]:
            if action == "turn on":
                row[x1:x2 + 1] = b"\x01" * width
            elif action == "turn off":
                row[x1:x2 + 1] = bytes(width)
            else:
                row[x1:x2 + 1] = row[x1:x2 + 1].translate(TOGGLE_TABLE)
    return sum(sum(row) for row in grid)


def part2(instructions):
    """Luminosità: "turn on" +1, "turn off" -1 (minimo 0), "toggle" +2.
    Qui i valori non stanno in 0/1, quindi si usano liste di interi aggiornate per fette."""
    grid = [[0] * SIZE for _ in range(SIZE)]
    for action, x1, y1, x2, y2 in instructions:
        for row in grid[y1:y2 + 1]:
            segment = row[x1:x2 + 1]
            if action == "turn on":
                row[x1:x2 + 1] = [value + 1 for value in segment]
            elif action == "turn off":
                row[x1:x2 + 1] = [max(value - 1, 0) for value in segment]
            else:
                row[x1:x2 + 1] = [value + 2 for value in segment]
    return sum(sum(row) for row in grid)


if __name__ == "__main__":
    assert part1(parse("turn on 0,0 through 999,999")) == 1_000_000
    assert part1(parse("toggle 0,0 through 999,0")) == 1000
    assert part1(parse("turn on 0,0 through 999,999\nturn off 499,499 through 500,500")) == 999_996
    assert part2(parse("turn on 0,0 through 0,0")) == 1
    assert part2(parse("toggle 0,0 through 999,999")) == 2_000_000
    data = parse(read_input(6, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
