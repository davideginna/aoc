"""2017 Day 3: Spiral Memory - distanza di Manhattan in una spirale di numeri."""
from itertools import product

from aoc import read_input


def parse(text):
    return int(text.strip())


def spiral_positions():
    """Genera le coordinate (x, y) delle celle della spirale, a partire dall'origine.
    La spirale procede a destra, su, sinistra, giù con lati lunghi 1, 1, 2, 2, 3, 3, ..."""
    x, y = 0, 0
    yield x, y
    directions = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    side_length = 1
    turn = 0
    while True:
        dx, dy = directions[turn % 4]
        for _ in range(side_length):
            x, y = x + dx, y + dy
            yield x, y
        turn += 1
        if turn % 2 == 0:
            side_length += 1


def position_of(square):
    """Coordinate della cella numero `square` (la cella 1 è nell'origine)."""
    for number, position in enumerate(spiral_positions(), start=1):
        if number == square:
            return position


def part1(square):
    x, y = position_of(square)
    return abs(x) + abs(y)


def first_sum_larger_than(limit):
    """Riempie la spirale scrivendo in ogni cella la somma delle 8 celle vicine già scritte
    (la prima cella vale 1) e restituisce il primo valore maggiore di `limit`."""
    values = {(0, 0): 1}
    for x, y in spiral_positions():
        if (x, y) == (0, 0):
            continue
        value = sum(values.get((x + dx, y + dy), 0) for dx, dy in product((-1, 0, 1), repeat=2))
        if value > limit:
            return value
        values[(x, y)] = value


def part2(square):
    return first_sum_larger_than(square)


if __name__ == "__main__":
    assert part1(1) == 0
    assert part1(12) == 3
    assert part1(23) == 2
    assert part1(1024) == 31
    assert part2(1) == 2
    assert part2(5) == 10
    assert part2(747) == 806
    data = parse(read_input(3, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
