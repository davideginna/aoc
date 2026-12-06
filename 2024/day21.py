"""2024 Day 21: Keypad Conundrum - catene di robot che premono tastiere.

Idea: il costo (pressioni dell'umano) per far premere a un robot una sequenza di tasti si
calcola a coppie di tasti consecutivi, perché dopo ogni pressione tutti i robot "sopra" sono
di nuovo su 'A'. Per spostarsi da un tasto a un altro basta considerare due percorsi:
prima tutti i movimenti orizzontali e poi i verticali, o viceversa (zig-zag costano sempre di più),
scartando quelli che passano sulla casella vuota. Si prende il minimo ricorsivamente,
con memoizzazione su (sequenza, livelli rimanenti).
"""
from functools import cache

from aoc import read_input

EXAMPLE = "029A\n980A\n179A\n456A\n379A\n"

NUMERIC_KEYPAD = ["789", "456", "123", " 0A"]
DIRECTIONAL_KEYPAD = [" ^A", "<v>"]


def key_positions(rows):
    return {key: (r, c) for r, row in enumerate(rows) for c, key in enumerate(row)}


NUMERIC = key_positions(NUMERIC_KEYPAD)
DIRECTIONAL = key_positions(DIRECTIONAL_KEYPAD)


def parse(text):
    return text.split()


def candidate_moves(keypad, source, target):
    """Sequenze di frecce (terminate da 'A') per andare da source a target senza passare sul vuoto."""
    (r1, c1), (r2, c2) = keypad[source], keypad[target]
    gap = keypad[" "]
    vertical = ("v" if r2 > r1 else "^") * abs(r2 - r1)
    horizontal = (">" if c2 > c1 else "<") * abs(c2 - c1)
    moves = set()
    if (r1, c2) != gap:  # prima orizzontale: l'angolo è (r1, c2)
        moves.add(horizontal + vertical + "A")
    if (r2, c1) != gap:  # prima verticale: l'angolo è (r2, c1)
        moves.add(vertical + horizontal + "A")
    return moves


@cache
def directional_cost(sequence, robots):
    """Pressioni dell'umano per far digitare `sequence` su una tastiera direzionale
    manovrata attraverso `robots` robot intermedi."""
    if robots == 0:
        return len(sequence)
    total = 0
    for source, target in zip("A" + sequence, sequence):
        total += min(directional_cost(m, robots - 1) for m in candidate_moves(DIRECTIONAL, source, target))
    return total


def code_cost(code, directional_robots):
    """Pressioni dell'umano per digitare `code` sul tastierino numerico."""
    total = 0
    for source, target in zip("A" + code, code):
        total += min(directional_cost(m, directional_robots) for m in candidate_moves(NUMERIC, source, target))
    return total


def complexity_sum(codes, directional_robots):
    return sum(code_cost(code, directional_robots) * int(code[:-1]) for code in codes)


def part1(codes):
    return complexity_sum(codes, 2)


def part2(codes):
    """Stesso calcolo con 25 robot direzionali (il testo non fornisce un esempio per questa parte)."""
    return complexity_sum(codes, 25)


if __name__ == "__main__":
    assert code_cost("029A", 2) == 68
    assert part1(parse(EXAMPLE)) == 126384
    data = parse(read_input(21, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
