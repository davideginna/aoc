"""2018 Day 21: Chronal Conversion - quale valore del registro 0 fa terminare il programma.

Il registro 0 viene letto in un solo punto: l'istruzione `eqrr 3 0 5` (indice 28
nell'input), che fa terminare il programma se r3 == r0. Analisi a mano dell'input
(`#ip 2`):

    0..4    test di `bani` (123 & 456 == 72), irrilevante.
    5       r3 = 0
    6       r4 = r3 | 65536                      <- inizio di ogni "giro"
    7       r3 = SEED                            (1107552 nel mio input)
    8..12   r3 = (((r3 + (r4 & 255)) & 0xFFFFFF) * MULTIPLIER) & 0xFFFFFF
    13..16  se r4 < 256 salta al controllo (28)
    17..27  r4 = r4 // 256 (con un lento ciclo di ricerca), poi torna a 8
    28..30  se r3 == r0 termina, altrimenti torna a 6

Ad ogni giro quindi r3 assume un nuovo valore, che dipende solo dal precedente:
una sequenza che prima o poi si ripete.

Parte 1: il programma termina il prima possibile se r0 è il primo valore della
sequenza. Si ottiene simulando fino al primo arrivo all'istruzione di controllo.

Parte 2: il maggior numero di istruzioni (ma terminando) si ha con l'ultimo
valore nuovo prima che la sequenza si ripeta. Simulare l'elfcode sarebbe troppo
lento (la divisione per 256 è fatta per tentativi), quindi la sequenza è
riprodotta in Python con `next_value`. I primi valori vengono confrontati con
quelli della simulazione per verificare l'analisi.

Ipotesi sull'input (non garantita dal testo): la struttura descritta sopra; SEED
e MULTIPLIER vengono letti dalle istruzioni 7 e 11.
"""
from aoc import read_input

from .elfcode import parse_program, run

SEED_INSTRUCTION = 7  # seti SEED _ 3
MULTIPLIER_INSTRUCTION = 11  # muli 3 MULTIPLIER 3
MASK = 0xFFFFFF


def find_check(program):
    """Restituisce (indice, registro) dell'unica istruzione che confronta un registro con r0."""
    for index, (opcode, a, b, _) in enumerate(program):
        if opcode == "eqrr" and 0 in (a, b):
            return index, b if a == 0 else a
    raise ValueError("nessun confronto con il registro 0")


def simulated_values(data, count):
    """I primi `count` valori confrontati con r0, ottenuti simulando l'elfcode."""
    ip_register, program = data
    check_index, check_register = find_check(program)
    values = []

    def record(ip, registers):
        if ip == check_index:
            values.append(registers[check_register])
        return len(values) == count

    run(ip_register, program, [0] * 6, on_step=record)
    return values


def next_value(previous, seed, multiplier):
    """Un giro del programma (istruzioni 6..27) tradotto in Python."""
    high = previous | 65536
    value = seed
    while True:
        value = (((value + (high & 255)) & MASK) * multiplier) & MASK
        if high < 256:
            return value
        high //= 256


def values_until_repeat(data):
    """Tutti i valori confrontati con r0, in ordine, fino alla prima ripetizione."""
    _, program = data
    seed = program[SEED_INSTRUCTION][1]
    multiplier = program[MULTIPLIER_INSTRUCTION][2]
    seen = set()
    values = []
    value = next_value(0, seed, multiplier)
    while value not in seen:
        seen.add(value)
        values.append(value)
        value = next_value(value, seed, multiplier)
    return values


def part1(data):
    return simulated_values(data, 1)[0]


def part2(data):
    return values_until_repeat(data)[-1]


if __name__ == "__main__":
    data = parse_program(read_input(21, 2018))
    # Il testo non ha esempi: si verifica l'analisi confrontando con la simulazione.
    assert simulated_values(data, 3) == values_until_repeat(data)[:3]
    print("part1:", part1(data))
    print("part2:", part2(data))
