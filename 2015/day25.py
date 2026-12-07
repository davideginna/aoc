"""2015 Day 25: Let It Snow - codice nella griglia riempita per diagonali.

La cella (riga, colonna) è la n-esima in ordine di diagonale; il codice n-esimo è
20151125 * 252533^(n-1) mod 33554393, calcolato con l'esponenziazione modulare di pow().
"""
import re

from aoc import read_input

FIRST_CODE = 20151125
MULTIPLIER = 252533
MODULUS = 33554393


def parse(text):
    row, column = map(int, re.findall(r"\d+", text))
    return row, column


def position_index(row, column):
    """Indice (da 1) della cella: la diagonale d = riga + colonna - 1 inizia dopo d(d-1)/2 celle."""
    diagonal = row + column - 1
    return diagonal * (diagonal - 1) // 2 + column


def code_at(row, column):
    return FIRST_CODE * pow(MULTIPLIER, position_index(row, column) - 1, MODULUS) % MODULUS


def part1(data):
    return code_at(*data)


if __name__ == "__main__":
    assert position_index(4, 2) == 12
    assert code_at(2, 1) == 31916031
    assert code_at(6, 6) == 27995004
    data = parse(read_input(25, 2015))
    print("part1:", part1(data))
