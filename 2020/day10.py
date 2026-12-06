"""2020 Day 10: Adapter Array - catena di adattatori con salti di joltage da 1 a 3."""
from collections import Counter

from aoc import read_input

SMALL_EXAMPLE = "16\n10\n15\n5\n1\n11\n7\n19\n6\n12\n4\n"
LARGE_EXAMPLE = """28 33 18 42 31 14 46 20 48 47 24 23 49 45 19 38 39 11 1 32 25 35 8 17 7 9 4 2 34 10 3"""


def parse(text):
    return [int(value) for value in text.split()]


def full_chain(adapters):
    """Presa (0), adattatori in ordine crescente, dispositivo (massimo + 3)."""
    ordered = sorted(adapters)
    return [0] + ordered + [ordered[-1] + 3]


def part1(adapters):
    chain = full_chain(adapters)
    differences = Counter(b - a for a, b in zip(chain, chain[1:]))
    return differences[1] * differences[3]


def part2(adapters):
    """Programmazione dinamica: i modi per arrivare a un adattatore sono la somma dei
    modi per arrivare agli adattatori da cui è raggiungibile (fino a 3 jolt sotto)."""
    ways = {0: 1}
    for joltage in full_chain(adapters)[1:]:
        ways[joltage] = sum(ways.get(joltage - step, 0) for step in (1, 2, 3))
    return ways[max(ways)]


if __name__ == "__main__":
    assert part1(parse(SMALL_EXAMPLE)) == 7 * 5
    assert part1(parse(LARGE_EXAMPLE)) == 22 * 10
    assert part2(parse(SMALL_EXAMPLE)) == 8
    assert part2(parse(LARGE_EXAMPLE)) == 19208
    data = parse(read_input(10, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
