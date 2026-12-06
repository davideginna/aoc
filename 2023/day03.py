"""2023 Day 3: Gear Ratios - numeri adiacenti ai simboli di uno schema."""
from aoc import read_input

EXAMPLE = """467..114..
...*......
..35..633.
......#...
617*......
.....+.58.
..592.....
......755.
...$.*....
.664.598..
"""


def parse(text):
    """Restituisce (numeri, simboli).
    numeri: lista di (valore, riga, colonna iniziale, colonna finale esclusa);
    simboli: {(riga, colonna): carattere}."""
    numbers, symbols = [], {}
    for r, line in enumerate(text.strip().splitlines()):
        c = 0
        while c < len(line):
            if line[c].isdigit():
                start = c
                while c < len(line) and line[c].isdigit():
                    c += 1
                numbers.append((int(line[start:c]), r, start, c))
                continue
            if line[c] != ".":
                symbols[(r, c)] = line[c]
            c += 1
    return numbers, symbols


def neighbours(row, start, end):
    """Celle che circondano un numero (incluse le diagonali)."""
    for r in range(row - 1, row + 2):
        for c in range(start - 1, end + 1):
            yield r, c


def part1(data):
    numbers, symbols = data
    return sum(
        value for value, row, start, end in numbers
        if any(cell in symbols for cell in neighbours(row, start, end))
    )


def part2(data):
    """Raccoglie, per ogni '*', i numeri adiacenti; è un ingranaggio se sono esattamente due."""
    numbers, symbols = data
    adjacent_numbers = {cell: [] for cell, symbol in symbols.items() if symbol == "*"}
    for value, row, start, end in numbers:
        for cell in neighbours(row, start, end):
            if cell in adjacent_numbers:
                adjacent_numbers[cell].append(value)
    return sum(values[0] * values[1] for values in adjacent_numbers.values() if len(values) == 2)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 4361
    assert part2(parse(EXAMPLE)) == 467835
    data = parse(read_input(3, 2023))
    print("part1:", part1(data))
    print("part2:", part2(data))
