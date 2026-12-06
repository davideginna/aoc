"""2020 Day 12: Rain Risk - navigazione della nave con istruzioni N/S/E/W/L/R/F."""
from aoc import read_input

EXAMPLE = "F10\nN3\nF7\nR90\nF11\n"

# Coordinate (est, nord): positivo verso est e verso nord.
MOVES = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}


def parse(text):
    return [(line[0], int(line[1:])) for line in text.split()]


def rotate(vector, degrees):
    """Ruota (est, nord) in senso antiorario di `degrees` (multiplo di 90)."""
    x, y = vector
    for _ in range(degrees // 90 % 4):
        x, y = -y, x
    return x, y


def part1(instructions):
    """La nave si muove nella direzione indicata, F la sposta lungo la sua prua."""
    x, y = 0, 0
    heading = MOVES["E"]
    for action, value in instructions:
        if action in MOVES:
            dx, dy = MOVES[action]
            x, y = x + dx * value, y + dy * value
        elif action == "L":
            heading = rotate(heading, value)
        elif action == "R":
            heading = rotate(heading, -value)
        elif action == "F":
            x, y = x + heading[0] * value, y + heading[1] * value
    return abs(x) + abs(y)


def part2(instructions):
    """N/S/E/W spostano il waypoint (relativo alla nave), L/R lo ruotano attorno
    alla nave, F sposta la nave verso il waypoint `value` volte."""
    x, y = 0, 0
    waypoint = (10, 1)
    for action, value in instructions:
        if action in MOVES:
            dx, dy = MOVES[action]
            waypoint = (waypoint[0] + dx * value, waypoint[1] + dy * value)
        elif action == "L":
            waypoint = rotate(waypoint, value)
        elif action == "R":
            waypoint = rotate(waypoint, -value)
        elif action == "F":
            x, y = x + waypoint[0] * value, y + waypoint[1] * value
    return abs(x) + abs(y)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 25
    assert part2(parse(EXAMPLE)) == 286
    data = parse(read_input(12, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
