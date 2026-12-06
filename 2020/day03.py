"""2020 Day 3: Toboggan Trajectory - alberi incontrati scendendo in diagonale."""
from aoc import read_input

EXAMPLE = """..##.......
#...#...#..
.#....#..#.
..#.#...#.#
.#...##..#.
..#.##.....
.#.#.#....#
.#........#
#.##...#...
#...##....#
.#..#...#.#
"""

# Pendenze (destra, giù) da controllare nella parte 2.
SLOPES = [(1, 1), (3, 1), (5, 1), (7, 1), (1, 2)]


def parse(text):
    return text.split()


def count_trees(grid, right, down):
    """La mappa si ripete all'infinito verso destra: la colonna si prende modulo la larghezza."""
    width = len(grid[0])
    trees = 0
    for step, row in enumerate(range(0, len(grid), down)):
        if grid[row][(step * right) % width] == "#":
            trees += 1
    return trees


def part1(grid):
    return count_trees(grid, 3, 1)


def part2(grid):
    product = 1
    for right, down in SLOPES:
        product *= count_trees(grid, right, down)
    return product


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 7
    assert part2(parse(EXAMPLE)) == 336
    data = parse(read_input(3, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
