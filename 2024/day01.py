"""2024 Day 1: Historian Hysteria - confronto tra due liste di ID."""
from collections import Counter

from aoc import read_input

EXAMPLE = "3   4\n4   3\n2   5\n1   3\n3   9\n3   3\n"


def parse(text):
    numbers = list(map(int, text.split()))
    return numbers[0::2], numbers[1::2]


def part1(lists):
    left, right = lists
    return sum(abs(a - b) for a, b in zip(sorted(left), sorted(right)))


def part2(lists):
    left, right = lists
    occurrences = Counter(right)
    return sum(n * occurrences[n] for n in left)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 11
    assert part2(parse(EXAMPLE)) == 31
    data = parse(read_input(1, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
