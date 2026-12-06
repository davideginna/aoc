"""2023 Day 9: Mirage Maintenance - estrapolazione di sequenze tramite differenze successive."""
from aoc import read_input

DAY = 9
EXAMPLE = "0 3 6 9 12 15\n1 3 6 10 15 21\n10 13 16 21 30 45\n"


def parse(text):
    return [list(map(int, line.split())) for line in text.strip().splitlines()]


def next_value(sequence):
    """Il valore successivo è l'ultimo elemento più il successivo della sequenza delle differenze
    (ricorsione fino a una sequenza tutta di zeri)."""
    if all(v == 0 for v in sequence):
        return 0
    differences = [b - a for a, b in zip(sequence, sequence[1:])]
    return sequence[-1] + next_value(differences)


def previous_value(sequence):
    """Estrapolare all'indietro equivale a estrapolare in avanti la sequenza rovesciata."""
    return next_value(sequence[::-1])


def part1(histories):
    return sum(next_value(h) for h in histories)


def part2(histories):
    return sum(previous_value(h) for h in histories)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 114
    assert part2(parse(EXAMPLE)) == 2
    data = parse(read_input(DAY, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
