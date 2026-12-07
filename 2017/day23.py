"""2017 Day 23: Coprocessor Conflagration - lo stesso assembly del day 18, con sub e jnz.

Parte 2: il programma, con a=1, è troppo lento da simulare. Analizzandolo a mano
(l'input è stato tradotto in pseudocodice) fa questo:

    b = <valore iniziale>; c = b + 17000      # calcolati dalle prime 8 istruzioni
    for b in range(b, c + 1, 17):
        f = 1
        for d in range(2, b):
            for e in range(2, b):
                if d * e == b: f = 0          # b ha un divisore -> non è primo
        if f == 0: h += 1

cioè h conta i numeri NON primi tra b e c (inclusi) con passo 17.
La soluzione esegue solo le istruzioni iniziali per ricavare b e c, legge il passo
dalla penultima istruzione (`sub b -17`) e conta i non primi direttamente.
Ipotesi sull'input: ha questa struttura (le istruzioni di inizializzazione finiscono
alla prima `set f 1`, e la penultima istruzione è l'incremento di b).
"""
from collections import defaultdict

from aoc import read_input

from .day18 import parse, operand_value


def run(program, registers, stop_at=None):
    """Esegue il programma (set/sub/mul/jnz) finché esce dal programma o raggiunge
    l'istruzione di indice `stop_at`. Restituisce quante volte è stata eseguita mul."""
    pc = 0
    mul_count = 0
    while 0 <= pc < len(program) and pc != stop_at:
        op, x, y = program[pc]
        if op == "jnz":
            if operand_value(registers, x) != 0:
                pc += operand_value(registers, y)
                continue
        elif op == "set":
            registers[x] = operand_value(registers, y)
        elif op == "sub":
            registers[x] -= operand_value(registers, y)
        elif op == "mul":
            registers[x] *= operand_value(registers, y)
            mul_count += 1
        pc += 1
    return mul_count


def is_prime(n):
    if n < 2:
        return False
    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1
    return True


def part1(program):
    return run(program, defaultdict(int))


def count_non_primes(program, a):
    """Valore finale di h calcolato con l'analisi (vedi la docstring del modulo):
    numero di non primi in range(b, c + 1, step), con b e c ricavati eseguendo l'inizializzazione."""
    registers = defaultdict(int)
    registers["a"] = a
    end_of_setup = program.index(("set", "f", "1"))
    run(program, registers, stop_at=end_of_setup)
    op, register, negative_step = program[-2]
    assert (op, register) == ("sub", "b"), "struttura dell'input diversa da quella analizzata"
    step = -int(negative_step)
    return sum(not is_prime(b) for b in range(registers["b"], registers["c"] + 1, step))


def simulated_h(program, a):
    """Valore finale di h ottenuto simulando davvero il programma (fattibile solo con a=0)."""
    registers = defaultdict(int)
    registers["a"] = a
    run(program, registers)
    return registers["h"]


def part2(program):
    return count_non_primes(program, a=1)


if __name__ == "__main__":
    # Il testo non fornisce esempi: la parte 1 è una semplice simulazione.
    data = parse(read_input(23, 2017))
    # Verifica dell'analisi: con a=0 il programma è abbastanza veloce da simulare,
    # e il valore di h deve coincidere con quello ricavato dall'analisi.
    assert simulated_h(data, a=0) == count_non_primes(data, a=0)
    print("part1:", part1(data))
    print("part2:", part2(data))
