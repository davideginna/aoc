"""Day 1: Secret Entrance - quadrante 0..99 che parte da 50."""
from aoc import read_input

EXAMPLE = "L68\nL30\nR48\nL5\nR60\nL55\nL1\nL99\nR14\nL82\n"


def parse(text):
    return [(line[0], int(line[1:])) for line in text.split()]


def part1(rotations):
    position, zeros = 50, 0
    for direction, distance in rotations:
        step = -distance if direction == "L" else distance
        position = (position + step) % 100
        zeros += position == 0
    return zeros


def part2(rotations):
    # Simulazione click per click: semplice e abbastanza veloce per l'input.
    position, zeros = 50, 0
    for direction, distance in rotations:
        step = -1 if direction == "L" else 1
        for _ in range(distance):
            position = (position + step) % 100
            zeros += position == 0
    return zeros


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3
    assert part2(parse(EXAMPLE)) == 6
    assert part2([("R", 1000)]) == 10
    print("part1:", part1(parse(read_input(1, 2025))))
    print("part2:", part2(parse(read_input(1, 2025))))
