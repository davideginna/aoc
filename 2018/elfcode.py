"""Linguaggio "elfcode" del 2018 (giorni 16, 19 e 21).

La macchina ha 6 registri interi (4 nel giorno 16). Ogni istruzione è
`opcode A B C` e scrive il risultato nel registro C. A seconda dell'opcode,
A e B sono interpretati come numero di registro ("r") o valore immediato ("i").

Nei giorni 19 e 21 la riga `#ip N` lega il puntatore all'istruzione al
registro N: prima di ogni istruzione il valore di ip viene copiato nel
registro, dopo l'istruzione il registro viene ricopiato in ip, che poi
avanza di 1. Così il programma può saltare scrivendo nel registro N.
"""


def _reg(regs, x):
    return regs[x]


def _imm(regs, x):
    return x


# opcode -> (come leggere A, come leggere B, operazione sui due valori).
# Per le operazioni "set" il secondo operando è ignorato.
OPERATIONS = {
    "addr": (_reg, _reg, lambda a, b: a + b),
    "addi": (_reg, _imm, lambda a, b: a + b),
    "mulr": (_reg, _reg, lambda a, b: a * b),
    "muli": (_reg, _imm, lambda a, b: a * b),
    "banr": (_reg, _reg, lambda a, b: a & b),
    "bani": (_reg, _imm, lambda a, b: a & b),
    "borr": (_reg, _reg, lambda a, b: a | b),
    "bori": (_reg, _imm, lambda a, b: a | b),
    "setr": (_reg, _imm, lambda a, b: a),
    "seti": (_imm, _imm, lambda a, b: a),
    "gtir": (_imm, _reg, lambda a, b: int(a > b)),
    "gtri": (_reg, _imm, lambda a, b: int(a > b)),
    "gtrr": (_reg, _reg, lambda a, b: int(a > b)),
    "eqir": (_imm, _reg, lambda a, b: int(a == b)),
    "eqri": (_reg, _imm, lambda a, b: int(a == b)),
    "eqrr": (_reg, _reg, lambda a, b: int(a == b)),
}

OPCODES = list(OPERATIONS)


def execute(opcode, a, b, c, registers):
    """Esegue un'istruzione e restituisce una NUOVA lista di registri."""
    read_a, read_b, operation = OPERATIONS[opcode]
    result = list(registers)
    result[c] = operation(read_a(registers, a), read_b(registers, b))
    return result


def parse_program(text):
    """Legge `#ip N` e le istruzioni. Restituisce (registro ip, lista di (opcode, a, b, c))."""
    lines = text.strip().splitlines()
    ip_register = int(lines[0].split()[1])
    program = []
    for line in lines[1:]:
        opcode, *args = line.split()
        program.append((opcode, *map(int, args)))
    return ip_register, program


def run(ip_register, program, registers, on_step=None):
    """Esegue il programma finché ip esce dal programma; restituisce i registri finali.

    `on_step(ip, registers)` è chiamata prima di ogni istruzione; se restituisce
    True l'esecuzione si interrompe subito (utile per osservare il programma).
    """
    registers = list(registers)
    ip = 0
    while 0 <= ip < len(program):
        registers[ip_register] = ip
        if on_step is not None and on_step(ip, registers):
            break
        opcode, a, b, c = program[ip]
        read_a, read_b, operation = OPERATIONS[opcode]
        registers[c] = operation(read_a(registers, a), read_b(registers, b))
        ip = registers[ip_register] + 1
    return registers
