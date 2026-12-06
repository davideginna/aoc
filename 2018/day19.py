"""2018 Day 19: Go With The Flow - programma elfcode con il puntatore all'istruzione in un registro.

Parte 1: si simula il programma (vedi elfcode.py).

Parte 2: partendo con il registro 0 a 1 la simulazione richiederebbe ~10^14
passi, quindi il programma dell'input è stato analizzato a mano. Con `#ip 4`:

    0      salta all'inizializzazione (istruzioni 17..35), che calcola un numero
           N nel registro 5 e torna all'istruzione 1. Con r0 = 1 l'inizializzazione
           aggiunge a N una quantità molto più grande e poi azzera r0.
    1..16  il cuore del programma, equivalente a:
               for r1 in 1..N:
                   for r3 in 1..N:
                       if r1 * r3 == N: r0 += r1
           cioè r0 = somma dei divisori di N; poi il programma termina.

La soluzione quindi simula solo l'inizializzazione (finché ip torna a 1), legge
N dal registro confrontato dall'istruzione `eqrr` del ciclo interno e calcola la
somma dei divisori in O(sqrt N).

Ipotesi sull'input (non garantita dal testo): la struttura descritta sopra, con
il ciclo che inizia all'istruzione 1 e un'unica `eqrr` che confronta il prodotto
con N. Il calcolo per r0 = 0 viene verificato contro la simulazione completa.
"""
from aoc import read_input

from .elfcode import parse_program, run

EXAMPLE = """#ip 0
seti 5 0 1
seti 6 0 2
addi 0 1 0
addr 1 2 3
setr 1 0 0
seti 8 0 4
seti 9 0 5
"""

LOOP_START = 1  # prima istruzione del doppio ciclo, dopo l'inizializzazione


def part1(data):
    ip_register, program = data
    return run(ip_register, program, [0] * 6)[0]


def target_number(data, register0):
    """Simula l'inizializzazione e restituisce N, il numero di cui si sommano i divisori."""
    ip_register, program = data
    registers = run(ip_register, program, [register0, 0, 0, 0, 0, 0],
                    on_step=lambda ip, regs: ip == LOOP_START)
    # Nel ciclo l'istruzione `eqrr prodotto N risultato` confronta il prodotto con N.
    _, _, n_register, _ = next(instr for instr in program if instr[0] == "eqrr")
    return registers[n_register]


def sum_of_divisors(n):
    total = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            total += d
            if d != n // d:
                total += n // d
        d += 1
    return total


def part2(data):
    return sum_of_divisors(target_number(data, register0=1))


if __name__ == "__main__":
    assert part1(parse_program(EXAMPLE)) == 6
    data = parse_program(read_input(19, 2018))
    answer1 = part1(data)
    # Verifica dell'analisi: con r0 = 0 la formula deve dare lo stesso risultato della simulazione.
    assert sum_of_divisors(target_number(data, register0=0)) == answer1
    print("part1:", answer1)
    print("part2:", part2(data))
