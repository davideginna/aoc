"""2020 Day 5: Binary Boarding - codici dei posti come numeri binari."""
from aoc import read_input


def parse(text):
    return text.split()


def seat_id(code):
    """F/L indicano la metà inferiore (bit 0), B/R quella superiore (bit 1).
    L'ID è riga * 8 + colonna, cioè proprio il numero binario a 10 bit dell'intero codice."""
    binary = code.translate(str.maketrans("FBLR", "0101"))
    return int(binary, 2)


def part1(codes):
    return max(seat_id(code) for code in codes)


def part2(codes):
    """Il nostro posto è l'unico ID mancante i cui vicini (ID - 1 e ID + 1) sono presenti."""
    taken = {seat_id(code) for code in codes}
    for candidate in range(min(taken) + 1, max(taken)):
        if candidate not in taken and candidate - 1 in taken and candidate + 1 in taken:
            return candidate


if __name__ == "__main__":
    assert seat_id("FBFBBFFRLR") == 357
    assert seat_id("BFFFBBFRRR") == 567
    assert seat_id("FFFBBBFRRR") == 119
    assert seat_id("BBFFBBFRLL") == 820
    data = parse(read_input(5, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
