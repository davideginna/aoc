"""Advent of Code 2026 - Day 2: Fulminating Farmland.

Waypoints repeat in the color cycle r, o, y, g, b, v. The robot starts on a red
waypoint and, for each instruction, moves forward to the next waypoint of the
given color (at least 1 step, at most 6).

Part 1: total distance traveled by the program.
Part 2: rearrange the program greedily so that every move is as long as
        possible, then report the total distance.

Usage: python3 solution.py [input_file]   (default: input.txt next to this file)
"""

import sys
from collections import Counter
from pathlib import Path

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


def main() -> None:
    default_input = Path(__file__).with_name("input.txt")
    input_path = Path(sys.argv[1]) if len(sys.argv) > 1 else default_input
    program = parse_program(input_path.read_text())
    print("Part 1:", part1(program))
    print("Part 2:", part2(program))


if __name__ == "__main__":
    main()
