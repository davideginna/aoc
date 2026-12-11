"""2026 Day 11: Sprawling Warehouse

The input is a program for a one-register machine (the accumulator). Each line
is either `acc = acc + X` or `acc = X - acc`, optionally followed by a
condition `if acc < Y` / `if acc > Y`; the instruction runs only when the
condition holds. The program runs once, top to bottom.

Part 1: start with the item number 2026 and report the final accumulator.

Part 2: count every starting value (any integer) that ends at 2026.
Following each start separately is hopeless (there are infinitely many) and
splitting the start line into affine pieces grows exponentially with the
number of conditions. Instead the program is run on a *count function*:
count(v) = how many starts currently have acc == v. Initially it is 1 for
every integer. An instruction moves the values where its condition holds
(shift by X, or reflect v -> X - v) and leaves the others; the moved and
unmoved parts are added together. count stays piecewise constant, and each
instruction adds only a few breakpoints, so it is stored as a list of
segments (low, high, count). The answer is count(2026) at the end.
"""
import re
from math import inf

from aoc import read_input

ITEM_NUMBER = 2026

INSTRUCTION = re.compile(
    r"acc = (?:acc \+ (?P<add>-?\d+)|(?P<sub>-?\d+) - acc)"
    r"(?: if acc (?P<op>[<>]) (?P<limit>-?\d+))?"
)


def parse(text: str) -> list[tuple]:
    """Return (kind, x, op, limit) per line; kind is "add" or "sub", op is None if unconditional."""
    program = []
    for line in text.splitlines():
        match = INSTRUCTION.fullmatch(line.strip())
        if match is None:
            raise ValueError(f"unknown instruction: {line!r}")
        kind = "add" if match["add"] is not None else "sub"
        x = int(match[kind])
        limit = int(match["limit"]) if match["op"] else None
        program.append((kind, x, match["op"], limit))
    return program


def run(program: list[tuple], acc: int) -> int:
    for kind, x, op, limit in program:
        if op == "<" and not acc < limit:
            continue
        if op == ">" and not acc > limit:
            continue
        acc = acc + x if kind == "add" else x - acc
    return acc


def part1(text: str) -> int:
    return run(parse(text), ITEM_NUMBER)


# A segment (low, high, count) says that every value low..high (inclusive)
# is reached by `count` starts. The ends may be -inf / inf.


def merge(segments: list[tuple]) -> list[tuple]:
    """Sum overlapping segments into sorted, disjoint segments (zero counts dropped)."""
    delta = {}  # value -> change of count when the sweep reaches that value
    for low, high, count in segments:
        delta[low] = delta.get(low, 0) + count
        if high != inf:
            delta[high + 1] = delta.get(high + 1, 0) - count
    result = []
    count = 0
    points = sorted(delta)
    for point, next_point in zip(points, points[1:] + [inf]):
        count += delta[point]
        if count and point < next_point:
            high = next_point - 1 if next_point != inf else inf
            if result and result[-1][2] == count and result[-1][1] + 1 == point:
                result[-1] = (result[-1][0], high, count)
            else:
                result.append((point, high, count))
    return result


def condition_range(op, limit) -> tuple:
    """Values low..high for which the condition holds."""
    if op is None:
        return -inf, inf
    return (-inf, limit - 1) if op == "<" else (limit + 1, inf)


def step(segments: list[tuple], instruction: tuple) -> list[tuple]:
    kind, x, op, limit = instruction
    cond_low, cond_high = condition_range(op, limit)
    result = []
    for low, high, count in segments:
        # Part of the segment where the condition fails: values stay.
        if low < cond_low:
            result.append((low, min(high, cond_low - 1), count))
        if high > cond_high:
            result.append((max(low, cond_high + 1), high, count))
        # Part where it holds: values move.
        moved_low, moved_high = max(low, cond_low), min(high, cond_high)
        if moved_low <= moved_high:
            if kind == "add":
                result.append((moved_low + x, moved_high + x, count))
            else:
                result.append((x - moved_high, x - moved_low, count))
    return merge(result)


def count_starts(program: list[tuple], target: int) -> int:
    segments = [(-inf, inf, 1)]
    for instruction in program:
        segments = step(segments, instruction)
    for low, high, count in segments:
        if low <= target <= high:
            if count == inf:
                raise ValueError("infinitely many starts")
            return count
    return 0


def part2(text: str) -> int:
    return count_starts(parse(text), ITEM_NUMBER)


EXAMPLE = """\
acc = acc + 48 if acc < 460
acc = 1538 - acc
acc = 2109 - acc if acc > 1055
acc = acc + 513
acc = acc + -8 if acc > 1554
acc = 3937 - acc
acc = 4773 - acc if acc > 2385
acc = acc + 1 if acc > 2380
acc = 4765 - acc if acc < 2382
acc = acc + -1 if acc < 2384
acc = 4769 - acc if acc < 2385
acc = acc + -359
"""


if __name__ == "__main__":
    assert part1(EXAMPLE) == 3545
    assert part2(EXAMPLE) == 40
    data = read_input(11, 2026)
    print("part1:", part1(data))
    print("part2:", part2(data))
