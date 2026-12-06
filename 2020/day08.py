"""2020 Day 8: Handheld Halting - console con istruzioni acc/jmp/nop e ciclo infinito."""
from aoc import read_input

EXAMPLE = """nop +0
acc +1
jmp +4
acc +3
jmp -3
acc -99
acc +1
jmp -4
acc +6
"""

# Scambio usato nella parte 2 per riparare l'istruzione corrotta.
SWAPPED = {"jmp": "nop", "nop": "jmp"}


def parse(text):
    """Ogni istruzione diventa (operazione, argomento intero)."""
    program = []
    for line in text.strip().splitlines():
        operation, argument = line.split()
        program.append((operation, int(argument)))
    return program


def run(program):
    """Esegue il programma finché non ripete un'istruzione o esce dalla fine.
    Restituisce (accumulatore, True se è terminato normalmente, cioè subito dopo l'ultima istruzione)."""
    accumulator = 0
    pointer = 0
    executed = set()
    while 0 <= pointer < len(program):
        if pointer in executed:
            return accumulator, False
        executed.add(pointer)
        operation, argument = program[pointer]
        if operation == "acc":
            accumulator += argument
            pointer += 1
        elif operation == "jmp":
            pointer += argument
        else:  # nop
            pointer += 1
    return accumulator, pointer == len(program)


def part1(program):
    accumulator, _ = run(program)
    return accumulator


def part2(program):
    """Prova a scambiare jmp <-> nop una istruzione alla volta finché il programma termina.
    Al massimo len(program) esecuzioni da O(len(program)) passi: abbastanza veloce."""
    for index, (operation, argument) in enumerate(program):
        if operation not in SWAPPED:
            continue
        patched = program[:index] + [(SWAPPED[operation], argument)] + program[index + 1:]
        accumulator, terminated = run(patched)
        if terminated:
            return accumulator


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 5
    assert part2(parse(EXAMPLE)) == 8
    data = parse(read_input(8, 2020))
    print("part1:", part1(data))
    print("part2:", part2(data))
