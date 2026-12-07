"""2016 Day 2: Bathroom Security - movimenti su un tastierino, fermandosi ai bordi."""
from aoc import read_input

EXAMPLE = "ULL\nRRDDD\nLURDL\nUUUUD\n"

# Tastierino come griglia di righe; " " indica una posizione senza tasto.
SQUARE_KEYPAD = ["123", "456", "789"]
DIAMOND_KEYPAD = [
    "  1  ",
    " 234 ",
    "56789",
    " ABC ",
    "  D  ",
]

MOVES = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}


def parse(text):
    return text.split()


def find_key(keypad, key):
    return next((r, c) for r, row in enumerate(keypad) for c, ch in enumerate(row) if ch == key)


def is_key(keypad, row, col):
    return 0 <= row < len(keypad) and 0 <= col < len(keypad[row]) and keypad[row][col] != " "


def bathroom_code(lines, keypad):
    """Ogni riga parte dal tasto finale della precedente (all'inizio dal "5");
    le mosse che porterebbero fuori dal tastierino vengono ignorate."""
    row, col = find_key(keypad, "5")
    code = ""
    for line in lines:
        for move in line:
            new_row, new_col = row + MOVES[move][0], col + MOVES[move][1]
            if is_key(keypad, new_row, new_col):
                row, col = new_row, new_col
        code += keypad[row][col]
    return code


def part1(lines):
    return bathroom_code(lines, SQUARE_KEYPAD)


def part2(lines):
    return bathroom_code(lines, DIAMOND_KEYPAD)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "1985"
    assert part2(parse(EXAMPLE)) == "5DB3"
    data = parse(read_input(2, 2016))
    print("part1:", part1(data))
    print("part2:", part2(data))
