"""2017 Day 10: Knot Hash - inversioni di sottoliste in una lista circolare.

`knot_hash` è riusata anche dal giorno 14."""
from functools import reduce
from operator import xor

from aoc import read_input

LIST_SIZE = 256
LENGTH_SUFFIX = [17, 31, 73, 47, 23]
ROUNDS = 64
BLOCK_SIZE = 16


def knot_rounds(lengths, rounds, size=LIST_SIZE):
    """Esegue `rounds` giri di inversioni e restituisce la lista risultante.

    Per ogni lunghezza si inverte la sottolista circolare che parte dalla posizione corrente,
    poi si avanza di lunghezza + skip; skip cresce di 1 a ogni passo. Posizione e skip
    si conservano tra un giro e l'altro."""
    numbers = list(range(size))
    position = 0
    skip = 0
    for _ in range(rounds):
        for length in lengths:
            indexes = [(position + i) % size for i in range(length)]
            reversed_values = [numbers[i] for i in reversed(indexes)]
            for index, value in zip(indexes, reversed_values):
                numbers[index] = value
            position = (position + length + skip) % size
            skip += 1
    return numbers


def part1(text, size=LIST_SIZE):
    lengths = [int(x) for x in text.split(",")]
    numbers = knot_rounds(lengths, rounds=1, size=size)
    return numbers[0] * numbers[1]


def knot_hash(text):
    """Knot hash completo di una stringa, come 32 cifre esadecimali.

    Le lunghezze sono i codici ASCII dei caratteri più un suffisso fisso; dopo 64 giri
    la lista (sparse hash) si riduce a 16 numeri facendo lo XOR di blocchi da 16 (dense hash)."""
    lengths = [ord(char) for char in text] + LENGTH_SUFFIX
    sparse_hash = knot_rounds(lengths, rounds=ROUNDS)
    dense_hash = [
        reduce(xor, sparse_hash[start:start + BLOCK_SIZE])
        for start in range(0, LIST_SIZE, BLOCK_SIZE)
    ]
    return "".join(f"{number:02x}" for number in dense_hash)


def part2(text):
    return knot_hash(text)


if __name__ == "__main__":
    assert part1("3,4,1,5", size=5) == 12
    assert part2("") == "a2582a3a0e66e6e86e3812dcb672a272"
    assert part2("AoC 2017") == "33efeb34ea91902bb2f59c9920caa6cd"
    assert part2("1,2,3") == "3efbe78a8d82f29979031a4aa0b16a9d"
    assert part2("1,2,4") == "63960835bcdc130f0b66d7ff4f6a5a8e"
    data = read_input(10, 2017).strip()
    print("part1:", part1(data))
    print("part2:", part2(data))
