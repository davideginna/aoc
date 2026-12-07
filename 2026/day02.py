"""2026 Day 2: Fulminating Farmland

Waypoints repeat in the color cycle r, o, y, g, b, v. The robot starts on a red
waypoint and, for each instruction, moves forward to the next waypoint of the
given color (at least 1 step, at most 6).

Part 1: total distance traveled by the program.
Part 2: rearrange the program greedily so that every move is as long as
        possible, then report the total distance.
"""
from collections import Counter

from aoc import read_input

COLOR_CYCLE = "roygbv"


def parse_program(text: str) -> str:
    """The program is a string of color letters; whitespace/newlines are ignored."""
    return "".join(text.split())


def step_distance(current: int, target: int) -> int:
    """Steps from cycle position `current` to the next waypoint at position `target`.

    Always strictly forward: going to the same color costs a full cycle (6).
    """
    cycle_length = len(COLOR_CYCLE)
    return (target - current - 1) % cycle_length + 1


def part1(program: str) -> int:
    position = COLOR_CYCLE.index("r")
    total = 0
    for color in program:
        target = COLOR_CYCLE.index(color)
        total += step_distance(position, target)
        position = target
    return total


def part2(program: str) -> int:
    # Greedy, as the puzzle prescribes: at each step use the remaining color
    # that is farthest ahead. Since all distances 1..6 map to distinct colors,
    # the best choice is never ambiguous. Checking the 6 colors from farthest
    # (same color, distance 6) to nearest (next color, distance 1) keeps this
    # O(len(program) * 6).
    remaining = Counter(program)
    cycle_length = len(COLOR_CYCLE)
    position = COLOR_CYCLE.index("r")
    total = 0
    for _ in range(len(program)):
        for distance in range(cycle_length, 0, -1):
            target = (position + distance) % cycle_length
            color = COLOR_CYCLE[target]
            if remaining[color] > 0:
                remaining[color] -= 1
                total += distance
                position = target
                break
    return total


if __name__ == "__main__":
    examples = {
        "obbvb": 16,
        "roygbv": 11,
        "vbgyor": 30,
        "vvvvvv": 35,
    }
    for program, expected in examples.items():
        assert part1(parse_program(program)) == expected
    examples = {
        "rybryb": 32,
        "vrvbvg": 33,
        "groovyyoyo": 55,
        "roygbvroygbvroygbv": 103,
    }
    for program, expected in examples.items():
        assert part2(parse_program(program)) == expected
    data = parse_program(read_input(2, 2026))
    print("part1:", part1(data))
    print("part2:", part2(data))
