"""2024 Day 18: RAM Run - BFS su una griglia in cui cadono byte che bloccano le celle.

Parte 2: aggiungere byte può solo togliere cammini, quindi "l'uscita è raggiungibile
dopo k byte" è monotona in k e si può cercare con una ricerca binaria il primo k
per cui non lo è più.
"""
from collections import deque

from aoc import read_input

EXAMPLE = """5,4
4,2
4,5
3,0
2,1
6,3
2,4
1,5
0,6
3,3
2,6
5,1
1,2
5,5
2,5
6,5
1,4
0,4
6,4
1,1
6,1
1,0
0,5
1,6
2,0
"""

SIZE = 70
FALLEN = 1024
EXAMPLE_SIZE = 6
EXAMPLE_FALLEN = 12


def parse(text):
    """Lista delle coordinate (x, y) dei byte, nell'ordine di caduta."""
    return [tuple(map(int, line.split(","))) for line in text.strip().splitlines()]


def shortest_path_length(blocked, size):
    """Numero minimo di passi da (0, 0) a (size, size), oppure None se irraggiungibile."""
    target = (size, size)
    distances = {(0, 0): 0}
    queue = deque([(0, 0)])
    while queue:
        x, y = queue.popleft()
        if (x, y) == target:
            return distances[target]
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= nx <= size and 0 <= ny <= size and (nx, ny) not in blocked and (nx, ny) not in distances:
                distances[(nx, ny)] = distances[(x, y)] + 1
                queue.append((nx, ny))
    return None


def part1(byte_positions, size=SIZE, fallen=FALLEN):
    return shortest_path_length(set(byte_positions[:fallen]), size)



def part2(byte_positions, size=SIZE):
    """Coordinate "x,y" del primo byte che rende l'uscita irraggiungibile."""
    # Invariante: con `reachable` byte l'uscita è raggiungibile, con `blocked` byte no.
    reachable, blocked = 0, len(byte_positions)
    while blocked - reachable > 1:
        middle = (reachable + blocked) // 2
        if shortest_path_length(set(byte_positions[:middle]), size) is None:
            blocked = middle
        else:
            reachable = middle
    x, y = byte_positions[blocked - 1]
    return f"{x},{y}"


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), EXAMPLE_SIZE, EXAMPLE_FALLEN) == 22
    assert part2(parse(EXAMPLE), EXAMPLE_SIZE) == "6,1"
    data = parse(read_input(18, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
