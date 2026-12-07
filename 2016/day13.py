"""2016 Day 13: A Maze of Twisty Little Cubicles - BFS in un labirinto definito da una formula."""
from collections import deque

from aoc import read_input

START = (1, 1)


def parse(text):
    return int(text.strip())


def is_open(x, y, favorite_number):
    """Spazio aperto se la formula del testo ha un numero pari di bit a 1."""
    value = x * x + 3 * x + 2 * x * y + y + y * y + favorite_number
    return bin(value).count("1") % 2 == 0


def distances(favorite_number, max_steps):
    """BFS da START: distanza di ogni cella aperta raggiungibile in al più max_steps passi."""
    distance = {START: 0}
    queue = deque([START])
    while queue:
        x, y = queue.popleft()
        if distance[(x, y)] == max_steps:
            continue
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if nx >= 0 and ny >= 0 and (nx, ny) not in distance and is_open(nx, ny, favorite_number):
                distance[(nx, ny)] = distance[(x, y)] + 1
                queue.append((nx, ny))
    return distance


def fewest_steps(favorite_number, target):
    """Allarga la BFS finché il bersaglio non è raggiunto."""
    max_steps = 64
    while target not in (reached := distances(favorite_number, max_steps)):
        max_steps *= 2
    return reached[target]


def part1(favorite_number):
    return fewest_steps(favorite_number, (31, 39))


def part2(favorite_number):
    return len(distances(favorite_number, 50))


if __name__ == "__main__":
    assert fewest_steps(10, (7, 4)) == 11
    favorite_number = parse(read_input(13, 2016))
    print("part1:", part1(favorite_number))
    print("part2:", part2(favorite_number))
