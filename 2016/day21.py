"""2016 Day 21: Scrambled Letters and Hash - permutazioni di una password.

Parte 2: invece di scrivere l'inversa di ogni operazione (quella di "rotate based on
position" è scomoda e per alcune lunghezze nemmeno univoca), si prova a rimescolare
tutte le 8! = 40320 permutazioni delle lettere finché una produce la password cercata.
"""
from itertools import permutations

from aoc import read_input

EXAMPLE = """swap position 4 with position 0
swap letter d with letter b
reverse positions 0 through 4
rotate left 1 step
move position 1 to position 4
move position 3 to position 0
rotate based on position of letter b
rotate based on position of letter d
"""


def parse(text):
    return [line.split() for line in text.strip().splitlines()]


def rotate_right(letters, steps):
    steps %= len(letters)
    return letters[-steps:] + letters[:-steps] if steps else letters


def apply_operation(letters, words):
    """Applica una singola istruzione (già divisa in parole) a una lista di lettere."""
    letters = list(letters)
    match words:
        case ["swap", "position", x, "with", "position", y]:
            x, y = int(x), int(y)
            letters[x], letters[y] = letters[y], letters[x]
        case ["swap", "letter", a, "with", "letter", b]:
            x, y = letters.index(a), letters.index(b)
            letters[x], letters[y] = letters[y], letters[x]
        case ["rotate", "left", steps, _]:
            letters = rotate_right(letters, -int(steps))
        case ["rotate", "right", steps, _]:
            letters = rotate_right(letters, int(steps))
        case ["rotate", "based", "on", "position", "of", "letter", a]:
            index = letters.index(a)
            letters = rotate_right(letters, 1 + index + (1 if index >= 4 else 0))
        case ["reverse", "positions", x, "through", y]:
            x, y = int(x), int(y)
            letters[x:y + 1] = reversed(letters[x:y + 1])
        case ["move", "position", x, "to", "position", y]:
            letter = letters.pop(int(x))
            letters.insert(int(y), letter)
        case _:
            raise ValueError(f"istruzione sconosciuta: {' '.join(words)}")
    return letters


def scramble(password, operations):
    letters = list(password)
    for words in operations:
        letters = apply_operation(letters, words)
    return "".join(letters)


def part1(operations, password="abcdefgh"):
    return scramble(password, operations)


def unscramble(scrambled, operations):
    """Password originale che, rimescolata, dà scrambled (ricerca esaustiva)."""
    for candidate in permutations(sorted(scrambled)):
        if scramble(candidate, operations) == scrambled:
            return "".join(candidate)
    raise ValueError(f"nessuna password produce {scrambled}")


def part2(operations, scrambled="fbgdceah"):
    return unscramble(scrambled, operations)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE), password="abcde") == "decab"
    data = parse(read_input(21, 2016))
    print("part1:", part1(data))
    # Il testo non ha esempi per la parte 2: si verifica che sia l'inversa della parte 1.
    assert part2(data, scrambled=part1(data)) == "abcdefgh"
    print("part2:", part2(data))
