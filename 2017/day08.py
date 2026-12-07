"""2017 Day 8: I Heard You Like Registers - istruzioni condizionali su registri."""
import operator
from collections import defaultdict

from aoc import read_input

EXAMPLE = """b inc 5 if a > 1
a inc 1 if b < 5
c dec -10 if a >= 1
c inc -20 if c == 10
"""

COMPARISONS = {
    ">": operator.gt, "<": operator.lt, ">=": operator.ge,
    "<=": operator.le, "==": operator.eq, "!=": operator.ne,
}


def parse(text):
    """Ogni istruzione: (registro, delta con segno, registro condizione, operatore, valore)."""
    instructions = []
    for line in text.strip().splitlines():
        register, action, amount, _if, cond_register, cond_op, cond_value = line.split()
        delta = int(amount) if action == "inc" else -int(amount)
        instructions.append((register, delta, cond_register, cond_op, int(cond_value)))
    return instructions


def run(instructions):
    """Esegue il programma. Restituisce (registri finali, valore massimo mai raggiunto)."""
    registers = defaultdict(int)
    highest_ever = 0
    for register, delta, cond_register, cond_op, cond_value in instructions:
        if COMPARISONS[cond_op](registers[cond_register], cond_value):
            registers[register] += delta
            highest_ever = max(highest_ever, registers[register])
    return registers, highest_ever


def part1(instructions):
    registers, _ = run(instructions)
    return max(registers.values())


def part2(instructions):
    _, highest_ever = run(instructions)
    return highest_ever


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1
    assert part2(parse(EXAMPLE)) == 10
    data = parse(read_input(8, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
