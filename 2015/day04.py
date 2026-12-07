"""2015 Day 4: The Ideal Stocking Stuffer - mining di hash MD5 con zeri iniziali."""
import hashlib
from itertools import count

from aoc import read_input


def parse(text):
    return text.strip()


def lowest_number_with_zeros(secret_key, zeros):
    """Primo intero positivo n tale che md5(secret_key + n) inizi con `zeros` zeri esadecimali.

    L'hash del prefisso viene calcolato una sola volta e poi copiato a ogni tentativo.
    """
    prefix_hash = hashlib.md5(secret_key.encode())
    target = "0" * zeros
    for number in count(1):
        candidate = prefix_hash.copy()
        candidate.update(str(number).encode())
        if candidate.hexdigest().startswith(target):
            return number


def part1(secret_key):
    return lowest_number_with_zeros(secret_key, 5)


def part2(secret_key):
    return lowest_number_with_zeros(secret_key, 6)


if __name__ == "__main__":
    assert part1(parse("abcdef")) == 609043
    assert part1(parse("pqrstuv")) == 1048970
    data = parse(read_input(4, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
