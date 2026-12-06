"""2024 Day 17: Chronospatial Computer - interprete di una piccola macchina a 3 bit.

Parte 2 (ipotesi sull'input, vera sia per l'esempio sia per l'input reale, non
garantita dal testo in generale): il programma è un unico ciclo che a ogni giro
emette un valore, fa A = A >> 3 (istruzione "0,3") e torna all'inizio finché A != 0;
B e C vengono ricalcolati da A a ogni giro. Quindi l'ultimo valore emesso dipende
solo dai 3 bit più alti di A, il penultimo dai 6 più alti, e così via.
Si costruisce A a ritroso, 3 bit alla volta: si tengono tutti i candidati il cui
output coincide con la coda del programma (più cifre possono andare bene a ogni
passo) e alla fine si prende il minimo positivo.
"""
import re

from aoc import read_input

EXAMPLE = """Register A: 729
Register B: 0
Register C: 0

Program: 0,1,5,4,3,0
"""

PART2_EXAMPLE = """Register A: 2024
Register B: 0
Register C: 0

Program: 0,3,5,4,3,0
"""


def parse(text):
    """Restituisce (registri [A, B, C], programma come lista di interi)."""
    numbers = list(map(int, re.findall(r"\d+", text)))
    return numbers[:3], numbers[3:]


def combo_value(operand, a, b, c):
    """Operando "combo": 0-3 sono letterali, 4-6 sono i registri A, B, C."""
    if operand <= 3:
        return operand
    return (a, b, c)[operand - 4]


def run(registers, program):
    """Esegue il programma e restituisce la lista dei valori emessi da `out`."""
    a, b, c = registers
    pointer = 0
    output = []
    while pointer < len(program) - 1:
        opcode, operand = program[pointer], program[pointer + 1]
        pointer += 2
        if opcode == 0:  # adv
            a = a >> combo_value(operand, a, b, c)
        elif opcode == 1:  # bxl
            b = b ^ operand
        elif opcode == 2:  # bst
            b = combo_value(operand, a, b, c) % 8
        elif opcode == 3:  # jnz
            if a != 0:
                pointer = operand
        elif opcode == 4:  # bxc
            b = b ^ c
        elif opcode == 5:  # out
            output.append(combo_value(operand, a, b, c) % 8)
        elif opcode == 6:  # bdv
            b = a >> combo_value(operand, a, b, c)
        elif opcode == 7:  # cdv
            c = a >> combo_value(operand, a, b, c)
    return output


def part1(data):
    registers, program = data
    return ",".join(map(str, run(registers, program)))



def part2(data):
    registers, program = data
    _, b, c = registers
    candidates = [0]
    for length in range(1, len(program) + 1):
        wanted_tail = program[-length:]
        candidates = [
            a * 8 + digit
            for a in candidates
            for digit in range(8)
            if run([a * 8 + digit, b, c], program) == wanted_tail
        ]
    return min(a for a in candidates if a > 0)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "4,6,3,5,6,3,5,2,1,0"
    assert part2(parse(PART2_EXAMPLE)) == 117440
    data = parse(read_input(17, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
