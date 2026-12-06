"""Day 6: Trash Compactor - problemi disposti in colonne, separati da colonne vuote.

Attenzione: gli spazi sono significativi, quindi le righe non vanno strippate.
"""
from math import prod

from aoc import read_input

EXAMPLE = "123 328  51 64 \n 45 64  387 23 \n  6 98  215 314\n*   +   *   +  \n"


def parse(text):
    """Divide il foglio in blocchi di colonne: ogni blocco è un problema,
    restituito come (righe di numeri come testo, operatore)."""
    lines = text.rstrip("\n").split("\n")
    width = max(len(line) for line in lines)
    lines = [line.ljust(width) for line in lines]

    problems, start = [], 0
    for col in range(width + 1):
        is_separator = col == width or all(line[col] == " " for line in lines)
        if is_separator:
            if col > start:
                block = [line[start:col] for line in lines]
                problems.append((block[:-1], block[-1].strip()))
            start = col + 1
    return problems


def solve(numbers, operator):
    return sum(numbers) if operator == "+" else prod(numbers)


def part1(problems):
    return sum(solve([int(row) for row in rows], op) for rows, op in problems)


def part2(problems):
    """Ogni colonna del blocco è un numero letto dall'alto in basso.
    L'ordine delle colonne non conta: somma e prodotto sono commutativi."""
    total = 0
    for rows, op in problems:
        columns = ["".join(row[i] for row in rows).strip() for i in range(len(rows[0]))]
        total += solve([int(c) for c in columns if c], op)
    return total


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 4277556
    assert part2(parse(EXAMPLE)) == 3263827
    print("part1:", part1(parse(read_input(6, 2025))))
    print("part2:", part2(parse(read_input(6, 2025))))
