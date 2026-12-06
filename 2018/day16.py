"""2018 Day 16: Chronal Classification - dedurre il numero di ciascun opcode dai campioni.

Ogni campione mostra registri prima/dopo un'istruzione numerica. Per ogni numero
si tengono gli opcode compatibili con tutti i suoi campioni; poi si risolve per
eliminazione: un numero con un solo candidato fissa quell'opcode, che viene tolto
dagli altri, e così via.
"""
import re

from aoc import read_input

from .elfcode import OPCODES, execute

EXAMPLE = """Before: [3, 2, 1, 1]
9 2 1 2
After:  [3, 2, 2, 1]
"""


def ints(line):
    return list(map(int, re.findall(r"\d+", line)))


def parse(text):
    """Restituisce (campioni come (prima, istruzione, dopo), programma di test)."""
    samples_text, _, program_text = text.partition("\n\n\n\n")
    samples = []
    for block in samples_text.strip().split("\n\n"):
        before, instruction, after = map(ints, block.splitlines())
        samples.append((before, instruction, after))
    program = [ints(line) for line in program_text.strip().splitlines()]
    return samples, program


def matching_opcodes(sample):
    before, (_, a, b, c), after = sample
    return {op for op in OPCODES if execute(op, a, b, c, before) == after}


def part1(data):
    samples, _ = data
    return sum(len(matching_opcodes(s)) >= 3 for s in samples)


def resolve_opcode_numbers(samples):
    """Restituisce {numero: opcode} per eliminazione progressiva dei candidati."""
    candidates = {}
    for sample in samples:
        number = sample[1][0]
        candidates.setdefault(number, set(OPCODES))
        candidates[number] &= matching_opcodes(sample)

    known = {}
    while candidates:
        number, options = next((n, ops) for n, ops in candidates.items() if len(ops) == 1)
        opcode = options.pop()
        known[number] = opcode
        del candidates[number]
        for ops in candidates.values():
            ops.discard(opcode)
    return known


def part2(data):
    samples, program = data
    opcode_of = resolve_opcode_numbers(samples)
    registers = [0, 0, 0, 0]
    for number, a, b, c in program:
        registers = execute(opcode_of[number], a, b, c, registers)
    return registers[0]


if __name__ == "__main__":
    example_sample = parse(EXAMPLE)[0][0]
    assert matching_opcodes(example_sample) == {"mulr", "addi", "seti"}
    data = parse(read_input(16, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
