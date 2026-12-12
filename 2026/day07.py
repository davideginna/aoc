"""2026 Day 7: Lava Flows

The input describes named 2D locations in three ways:

    X is at 123,456             X = (123, 456)
    Y is -2,+8 from X           Y = X + (-2, 8)
    Z is between X and Y        Z = (X + Y) / 2

Part 1: the coordinates of SHOVEL.
Part 2: the coordinates of X.

Every instruction is a linear equation, and x and y never mix, so each axis is
a separate linear system. Following the instructions one at a time is enough
for SHOVEL, but not for X: X depends on locations that no chain of
instructions fixes directly. Some names are described more than once, and those
extra descriptions add equations that pin them down. So the solution solves the
whole system with Gauss-Jordan elimination over exact fractions; a location
is known when its row reduces to `name = constant`.

The system is sparse (each equation has at most three names), so rows are
dicts name -> coefficient.
"""
import re
from fractions import Fraction

from aoc import read_input

AT = re.compile(r"(\w+) is at (-?\d+),(-?\d+)")
FROM = re.compile(r"(\w+) is ([+-]\d+),([+-]\d+) from (\w+)")
BETWEEN = re.compile(r"(\w+) is between (\w+) and (\w+)")


def parse(text: str) -> tuple[list, list]:
    """One list of equations per axis. An equation is ({name: coefficient}, constant)."""
    equations = ([], [])
    for line in text.splitlines():
        if match := AT.fullmatch(line):
            name, x, y = match.groups()
            for axis, value in enumerate((x, y)):
                equations[axis].append(({name: 1}, int(value)))
        elif match := FROM.fullmatch(line):
            name, dx, dy, origin = match.groups()
            for axis, delta in enumerate((dx, dy)):
                equations[axis].append(({name: 1, origin: -1}, int(delta)))
        elif match := BETWEEN.fullmatch(line):
            name, first, second = match.groups()
            # 2*name - first - second = 0 (first and second may be the same name)
            row = {name: 2}
            for end in (first, second):
                row[end] = row.get(end, 0) - 1
            for axis in range(2):
                equations[axis].append((row, 0))
        else:
            raise ValueError(f"unknown instruction: {line!r}")
    return equations


def subtract(row: dict, constant: Fraction, factor: Fraction, other: dict, other_constant: Fraction):
    """row - factor * other, dropping zero coefficients."""
    result = dict(row)
    for name, coefficient in other.items():
        value = result.get(name, 0) - factor * coefficient
        if value:
            result[name] = value
        else:
            result.pop(name, None)
    return result, constant - factor * other_constant


def solve(equations: list) -> dict[str, Fraction]:
    """Values of the names that the equations determine uniquely."""
    pivots = {}  # pivot name -> (row with coefficient 1 on the pivot, constant)
    for row, constant in equations:
        row = {name: Fraction(c) for name, c in row.items() if c}
        constant = Fraction(constant)
        # Pivot rows mention no other pivot, so one pass removes them all.
        for name in [name for name in row if name in pivots]:
            row, constant = subtract(row, constant, row[name], *pivots[name])
        if not row:
            if constant:
                raise ValueError("contradictory instructions")
            continue
        pivot = next(iter(row))
        scale = row[pivot]
        row = {name: c / scale for name, c in row.items()}
        constant /= scale
        # Keep the system fully reduced: no other row mentions this pivot.
        for name, (other, other_constant) in pivots.items():
            if pivot in other:
                pivots[name] = subtract(other, other_constant, other[pivot], row, constant)
        pivots[pivot] = (row, constant)
    return {name: constant for name, (row, constant) in pivots.items() if len(row) == 1}


def locate(text: str, name: str) -> str:
    x_axis, y_axis = (solve(equations) for equations in parse(text))
    x, y = x_axis[name], y_axis[name]
    if x.denominator != 1 or y.denominator != 1:
        raise ValueError(f"{name} is not on integer coordinates")
    return f"{x},{y}"


def part1(text: str) -> str:
    return locate(text, "SHOVEL")


def part2(text: str) -> str:
    return locate(text, "X")


EXAMPLE = """\
A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B
"""


if __name__ == "__main__":
    assert part1(EXAMPLE) == "10185,13797"
    data = read_input(7, 2026)
    print("part1:", part1(data))
    print("part2:", part2(data))
