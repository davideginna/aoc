"""2017 Day 14: Disk Defragmentation - griglia 128x128 costruita con il knot hash del giorno 10."""
from aoc import read_input

from .day10 import knot_hash

GRID_SIZE = 128


def used_squares(key):
    """Insieme delle celle (riga, colonna) occupate: la riga r è il knot hash di "key-r" in binario."""
    used = set()
    for row in range(GRID_SIZE):
        bits = bin(int(knot_hash(f"{key}-{row}"), 16))[2:].zfill(GRID_SIZE)
        used.update((row, column) for column, bit in enumerate(bits) if bit == "1")
    return used


def part1(used):
    return len(used)


def part2(used):
    """Conta le regioni: componenti connesse di celle occupate adiacenti in orizzontale/verticale."""
    unvisited = set(used)
    regions = 0
    while unvisited:
        regions += 1
        to_visit = [unvisited.pop()]
        while to_visit:
            row, column = to_visit.pop()
            for neighbour in ((row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)):
                if neighbour in unvisited:
                    unvisited.remove(neighbour)
                    to_visit.append(neighbour)
    return regions


if __name__ == "__main__":
    example = used_squares("flqrgnkx")
    assert part1(example) == 8108
    assert part2(example) == 1242
    data = used_squares(read_input(14, 2017).strip())
    print("part1:", part1(data))
    print("part2:", part2(data))
