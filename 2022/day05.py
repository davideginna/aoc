"""2022 Day 5: Supply Stacks - spostamento di casse tra pile."""
import re

from aoc import read_input

EXAMPLE = """    [D]    
[N] [C]    
[Z] [M] [P]
 1   2   3 

move 1 from 2 to 1
move 3 from 1 to 3
move 2 from 2 to 1
move 1 from 1 to 2
"""


def parse(text):
    """Restituisce (pile, mosse).

    Ogni pila è una lista dal fondo alla cima. Nel disegno la lettera della pila i
    (contata da 0) si trova alla colonna 1 + 4 * i. Le mosse sono triple
    (quantità, pila di origine, pila di destinazione) con pile contate da 0.
    """
    drawing, moves_text = text.split("\n\n")
    *crate_rows, numbers_row = drawing.splitlines()
    stack_count = len(numbers_row.split())
    stacks = [[] for _ in range(stack_count)]
    for row in reversed(crate_rows):
        for i in range(stack_count):
            column = 1 + 4 * i
            if column < len(row) and row[column] != " ":
                stacks[i].append(row[column])
    moves = []
    for line in moves_text.strip().splitlines():
        count, source, target = map(int, re.findall(r"\d+", line))
        moves.append((count, source - 1, target - 1))
    return stacks, moves


def top_crates(stacks):
    return "".join(stack[-1] for stack in stacks if stack)


def part1(data):
    """La gru sposta una cassa alla volta, quindi il blocco spostato si inverte."""
    stacks = [list(stack) for stack in data[0]]
    for count, source, target in data[1]:
        for _ in range(count):
            stacks[target].append(stacks[source].pop())
    return top_crates(stacks)


def part2(data):
    """La gru sposta il blocco di casse tutto insieme, mantenendone l'ordine."""
    stacks = [list(stack) for stack in data[0]]
    for count, source, target in data[1]:
        moved = stacks[source][-count:]
        del stacks[source][-count:]
        stacks[target].extend(moved)
    return top_crates(stacks)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "CMZ"
    assert part2(parse(EXAMPLE)) == "MCD"
    data = parse(read_input(5, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
