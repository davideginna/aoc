"""2017 Day 18: Duet - interprete assembly; nella parte 2 due programmi comunicano con code.

Le funzioni `parse` e `operand_value` sono riusate anche dal day 23.
"""
from collections import defaultdict, deque

from aoc import read_input

EXAMPLE_1 = """set a 1
add a 2
mul a a
mod a 5
snd a
set a 0
rcv a
jgz a -1
set a 1
jgz a -2
"""

EXAMPLE_2 = """snd 1
snd 2
snd p
rcv a
rcv b
rcv c
rcv d
"""


def parse(text):
    """Ogni istruzione diventa una tupla (operazione, operando, ...)."""
    return [tuple(line.split()) for line in text.strip().splitlines()]


def operand_value(registers, operand):
    """Un operando è un numero intero oppure il nome di un registro."""
    if operand.isalpha():
        return registers[operand]
    return int(operand)


def execute_arithmetic(registers, op, x, y):
    """Esegue set/add/mul/mod; restituisce False se l'operazione non è aritmetica."""
    if op == "set":
        registers[x] = operand_value(registers, y)
    elif op == "add":
        registers[x] += operand_value(registers, y)
    elif op == "mul":
        registers[x] *= operand_value(registers, y)
    elif op == "mod":
        registers[x] %= operand_value(registers, y)
    else:
        return False
    return True


def part1(program):
    """snd suona una frequenza, rcv (con argomento non nullo) recupera l'ultima suonata."""
    registers = defaultdict(int)
    pc = 0
    last_sound = None
    while 0 <= pc < len(program):
        op, x, *rest = program[pc]
        y = rest[0] if rest else None
        if op == "snd":
            last_sound = operand_value(registers, x)
        elif op == "rcv":
            if operand_value(registers, x) != 0:
                return last_sound
        elif op == "jgz":
            if operand_value(registers, x) > 0:
                pc += operand_value(registers, y)
                continue
        else:
            execute_arithmetic(registers, op, x, y)
        pc += 1
    return last_sound


class DuetProgram:
    """Una delle due istanze della parte 2: snd invia all'altra, rcv attende un valore."""

    def __init__(self, program, program_id):
        self.program = program
        self.registers = defaultdict(int)
        self.registers["p"] = program_id
        self.pc = 0
        self.inbox = deque()
        self.sent_count = 0

    def run_until_blocked(self, outbox):
        """Esegue finché il programma termina o attende un valore che non c'è.
        Restituisce il numero di istruzioni eseguite (0 = era già bloccato)."""
        executed = 0
        while 0 <= self.pc < len(self.program):
            op, x, *rest = self.program[self.pc]
            y = rest[0] if rest else None
            if op == "snd":
                outbox.append(operand_value(self.registers, x))
                self.sent_count += 1
            elif op == "rcv":
                if not self.inbox:
                    return executed
                self.registers[x] = self.inbox.popleft()
            elif op == "jgz":
                if operand_value(self.registers, x) > 0:
                    self.pc += operand_value(self.registers, y)
                    executed += 1
                    continue
            else:
                execute_arithmetic(self.registers, op, x, y)
            self.pc += 1
            executed += 1
        return executed


def part2(program):
    """Alterna i due programmi finché nessuno dei due riesce più ad avanzare (deadlock o fine)."""
    program_0 = DuetProgram(program, 0)
    program_1 = DuetProgram(program, 1)
    while True:
        progress = program_0.run_until_blocked(program_1.inbox)
        progress += program_1.run_until_blocked(program_0.inbox)
        if progress == 0:
            return program_1.sent_count


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_1)) == 4
    assert part2(parse(EXAMPLE_2)) == 3
    data = parse(read_input(18, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
