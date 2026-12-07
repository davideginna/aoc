"""2015 Day 11: Corporate Policy - prossima password valida.

La password è trattata come un numero in base 26 ('a'..'z') da incrementare
finché non rispetta tutte le regole.
"""
from string import ascii_lowercase

from aoc import read_input

FORBIDDEN_LETTERS = set("iol")


def has_straight(password):
    """Contiene tre lettere consecutive crescenti, es. 'abc'."""
    codes = [ord(ch) for ch in password]
    return any(b == a + 1 and c == b + 1 for a, b, c in zip(codes, codes[1:], codes[2:]))


def has_two_pairs(password):
    """Contiene almeno due coppie diverse di lettere uguali (non sovrapposte)."""
    pairs = {a for a, b in zip(password, password[1:]) if a == b}
    return len(pairs) >= 2


def is_valid(password):
    return (has_straight(password)
            and not FORBIDDEN_LETTERS & set(password)
            and has_two_pairs(password))


def increment(password):
    """Incrementa come un contatore: 'xz' -> 'ya'."""
    letters = list(password)
    position = len(letters) - 1
    while letters[position] == "z":
        letters[position] = "a"
        position -= 1
    letters[position] = ascii_lowercase[ascii_lowercase.index(letters[position]) + 1]
    return "".join(letters)


def next_password(password):
    password = increment(password)
    while not is_valid(password):
        password = increment(password)
    return password


def part1(password):
    return next_password(password)


def part2(password):
    """La password successiva a quella della parte 1."""
    return next_password(next_password(password))


if __name__ == "__main__":
    assert not is_valid("hijklmmn")
    assert not is_valid("abbceffg")
    assert not is_valid("abbcegjk")
    assert next_password("abcdefgh") == "abcdffaa"
    assert next_password("ghijklmn") == "ghjaabcc"
    data = read_input(11, 2015).strip()
    print("part1:", part1(data))
    print("part2:", part2(data))
