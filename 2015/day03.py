"""2015 Day 3: Perfectly Spherical Houses in a Vacuum - case visitate su una griglia."""
from aoc import read_input

MOVES = {"^": (0, 1), "v": (0, -1), ">": (1, 0), "<": (-1, 0)}


def parse(text):
    return text.strip()


def visited_houses(moves):
    """Insieme delle case visitate partendo da (0, 0), inclusa quella di partenza."""
    x, y = 0, 0
    visited = {(x, y)}
    for move in moves:
        dx, dy = MOVES[move]
        x, y = x + dx, y + dy
        visited.add((x, y))
    return visited


def part1(moves):
    return len(visited_houses(moves))


def part2(moves):
    """Babbo Natale e Robo-Santa si alternano le mosse: le pari a lui, le dispari al robot."""
    return len(visited_houses(moves[0::2]) | visited_houses(moves[1::2]))


if __name__ == "__main__":
    assert part1(parse(">")) == 2
    assert part1(parse("^>v<")) == 4
    assert part1(parse("^v^v^v^v^v")) == 2
    assert part2(parse("^v")) == 3
    assert part2(parse("^>v<")) == 3
    assert part2(parse("^v^v^v^v^v")) == 11
    data = parse(read_input(3, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
