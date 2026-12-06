"""2019 Day 21: Springdroid Adventure - programmi springscript per saltare i buchi nello scafo.

I programmi springscript sono stati ricavati a mano ragionando sui sensori:

Parte 1 (WALK, sensori A-D): salta se c'è un buco in uno dei prossimi tre passi e il
punto d'atterraggio (D, quattro passi avanti) è terreno:
    J = (not A or not B or not C) and D
Saltare il prima possibile è sicuro perché un salto copre sempre esattamente 4 caselle.

Parte 2 (RUN, sensori A-I): come sopra, ma dopo l'atterraggio su D il droide deve poter
proseguire: o fa un passo (E è terreno) o salta di nuovo subito (H è terreno):
    J = (not A or not B or not C) and D and (E or H)

Non ci sono esempi eseguibili: come verifica si controlla che il programma di esempio del
testo ("NOT D J") faccia cadere il droide (nessun valore di danno nell'output).
"""
from aoc import read_input

from .intcode import Intcode, parse_program

# Il droide cade con questo programma (esempio del testo).
FALLING_EXAMPLE = ["NOT D J"]

WALK_SCRIPT = [
    "NOT A J",
    "NOT B T",
    "OR T J",
    "NOT C T",
    "OR T J",
    "AND D J",
]

RUN_SCRIPT = WALK_SCRIPT + [
    # T = E or H  (NOT E T; NOT T T copia E in T)
    "NOT E T",
    "NOT T T",
    "OR H T",
    "AND T J",
]


def run_springscript(program, script, command):
    """Carica lo script, avvia il droide con `command` (WALK o RUN) e restituisce il danno
    allo scafo, oppure None se il droide è caduto (in quel caso l'output è solo ASCII)."""
    droid = Intcode(program)
    for line in [*script, command]:
        droid.add_ascii_input(line + "\n")
    outputs = droid.run()
    if outputs and outputs[-1] > 127:
        return outputs[-1]
    return None


def part1(program):
    return run_springscript(program, WALK_SCRIPT, "WALK")


def part2(program):
    return run_springscript(program, RUN_SCRIPT, "RUN")


if __name__ == "__main__":
    data = parse_program(read_input(21, 2019))
    assert run_springscript(data, FALLING_EXAMPLE, "WALK") is None
    # Lo script della parte 1 non basta con i sensori estesi: deve cadere.
    assert run_springscript(data, WALK_SCRIPT, "RUN") is None
    print("part1:", part1(data))
    print("part2:", part2(data))
