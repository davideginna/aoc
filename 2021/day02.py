"""2021 Day 2: Dive! - comandi di movimento del sottomarino."""
from aoc import read_input

EXAMPLE = "forward 5\ndown 5\nforward 8\nup 3\ndown 8\nforward 2\n"


def parse(text):
    commands = []
    for line in text.strip().splitlines():
        direction, amount = line.split()
        commands.append((direction, int(amount)))
    return commands


def part1(commands):
    horizontal = depth = 0
    for direction, amount in commands:
        if direction == "forward":
            horizontal += amount
        elif direction == "down":
            depth += amount
        elif direction == "up":
            depth -= amount
    return horizontal * depth


def part2(commands):
    """down/up modificano la "mira"; forward avanza e scende di mira * amount."""
    horizontal = depth = aim = 0
    for direction, amount in commands:
        if direction == "forward":
            horizontal += amount
            depth += aim * amount
        elif direction == "down":
            aim += amount
        elif direction == "up":
            aim -= amount
    return horizontal * depth


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 150
    assert part2(parse(EXAMPLE)) == 900
    data = parse(read_input(2, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
