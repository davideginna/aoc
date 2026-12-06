"""2020 Day 25: Combo Breaker - handshake crittografico (logaritmo discreto piccolo)."""
from aoc import read_input

EXAMPLE = "5764801\n17807724\n"

MODULUS = 20201227
SUBJECT_NUMBER = 7


def parse(text):
    card_public_key, door_public_key = map(int, text.split())
    return card_public_key, door_public_key


def find_loop_size(public_key):
    """Numero di passi tali che 7^passi mod 20201227 == public_key (ricerca esaustiva:
    il modulo è circa 2*10^7, quindi bastano al più 20 milioni di moltiplicazioni)."""
    value, loop_size = 1, 0
    while value != public_key:
        value = value * SUBJECT_NUMBER % MODULUS
        loop_size += 1
    return loop_size


def transform(subject_number, loop_size):
    return pow(subject_number, loop_size, MODULUS)


def part1(public_keys):
    card_public_key, door_public_key = public_keys
    return transform(door_public_key, find_loop_size(card_public_key))


if __name__ == "__main__":
    assert find_loop_size(5764801) == 8
    assert find_loop_size(17807724) == 11
    assert part1(parse(EXAMPLE)) == 14897079
    data = parse(read_input(25, 2020))
    print("part1:", part1(data))
