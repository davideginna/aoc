"""2020 Day 2: Password Philosophy - verifica delle password secondo una policy."""
import re

from aoc import read_input

EXAMPLE = "1-3 a: abcde\n1-3 b: cdefg\n2-9 c: ccccccccc\n"

LINE_PATTERN = re.compile(r"(\d+)-(\d+) (\w): (\w+)")


def parse(text):
    """Ogni riga diventa (low, high, lettera, password)."""
    entries = []
    for line in text.strip().splitlines():
        low, high, letter, password = LINE_PATTERN.fullmatch(line).groups()
        entries.append((int(low), int(high), letter, password))
    return entries


def is_valid_by_count(low, high, letter, password):
    """La lettera compare tra low e high volte."""
    return low <= password.count(letter) <= high


def is_valid_by_position(first, second, letter, password):
    """Esattamente una delle due posizioni (contate da 1) contiene la lettera."""
    return (password[first - 1] == letter) != (password[second - 1] == letter)


def part1(entries):
    return sum(is_valid_by_count(*entry) for entry in entries)


def part2(entries):
    return sum(is_valid_by_position(*entry) for entry in entries)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 2
    assert part2(parse(EXAMPLE)) == 1
    data = parse(read_input(2, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
