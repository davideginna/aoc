"""2016 Day 18: Like a Rogue - righe di trappole generate da quella precedente.

Le quattro regole del testo si riducono a: una casella è trappola se e solo se le
caselle a sinistra e a destra (nella riga precedente) sono diverse; il centro non conta.

Per gestire velocemente 400000 righe, una riga è rappresentata come intero: il bit i
vale 1 se la casella i è una trappola. La riga successiva è allora
(riga << 1) XOR (riga >> 1), limitata alla larghezza: gli zeri che entrano dai bordi
sono proprio le caselle "sicure" immaginarie fuori dalla stanza.
"""
from aoc import read_input

EXAMPLE = ".^^.^.^^^^"

TRAP = "^"


def parse(text):
    return text.strip()


def to_bits(row):
    return sum(1 << i for i, ch in enumerate(row) if ch == TRAP)


def count_safe(first_row, rows):
    width = len(first_row)
    mask = (1 << width) - 1
    row, total = to_bits(first_row), 0
    for _ in range(rows):
        total += width - row.bit_count()
        row = ((row << 1) ^ (row >> 1)) & mask
    return total


def part1(first_row, rows=40):
    return count_safe(first_row, rows)


def part2(first_row):
    return count_safe(first_row, 400000)


if __name__ == "__main__":
    assert part1("..^^.", rows=3) == 6
    assert part1(EXAMPLE, rows=10) == 38
    data = parse(read_input(18, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
