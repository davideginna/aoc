"""2020 Day 1: Report Repair - voci della nota spese che sommano a 2020."""
from aoc import read_input

EXAMPLE = "1721\n979\n366\n299\n675\n1456\n"
TARGET = 2020


def parse(text):
    return [int(line) for line in text.split()]


def part1(entries):
    """Per ogni voce cerca il complemento a 2020 tra quelle già viste."""
    seen = set()
    for entry in entries:
        if TARGET - entry in seen:
            return entry * (TARGET - entry)
        seen.add(entry)


def part2(entries):
    """Fissata la prima voce, cerca la coppia restante con un insieme: O(n^2).

    Le tre voci devono essere in posizioni diverse; il controllo sui valori
    è equivalente perché le voci dell'input sono tutte distinte."""
    values = set(entries)
    for i, first in enumerate(entries):
        for second in entries[i + 1:]:
            third = TARGET - first - second
            if third in values and third not in (first, second):
                return first * second * third


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 514579
    assert part2(parse(EXAMPLE)) == 241861950
    data = parse(read_input(1, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
