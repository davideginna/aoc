"""2015 Day 1: Not Quite Lisp - piani raggiunti seguendo le parentesi."""
from aoc import read_input


def parse(text):
    return text.strip()


def floor_steps(instructions):
    """Restituisce il piano dopo ogni carattere: '(' sale di uno, ')' scende di uno."""
    floor = 0
    for char in instructions:
        floor += 1 if char == "(" else -1
        yield floor


def part1(instructions):
    return instructions.count("(") - instructions.count(")")


def part2(instructions):
    """Posizione (da 1) del primo carattere che porta al piano -1."""
    for position, floor in enumerate(floor_steps(instructions), start=1):
        if floor == -1:
            return position
    raise ValueError("Babbo Natale non entra mai nel seminterrato")


if __name__ == "__main__":
    assert part1(parse("(())")) == 0
    assert part1(parse(")())())")) == -3
    assert part2(parse(")")) == 1
    assert part2(parse("()())")) == 5
    data = parse(read_input(1, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
