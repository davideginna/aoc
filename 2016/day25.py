"""2016 Day 25: Clock Signal - valore iniziale di a che fa trasmettere 0, 1, 0, 1, ... all'infinito."""
from itertools import count

from aoc import read_input

from .assembunny import Computer, parse_program


def produces_clock_signal(program, initial_a):
    """Vero se il programma, partendo con a = initial_a, trasmette 0, 1, 0, 1, ... per sempre.

    "Per sempre" si verifica così: si memorizza lo stato completo della macchina subito dopo
    ogni out. Se uno stato si ripete, l'esecuzione da lì in poi è periodica; se fino a quel
    punto il segnale è stato alternato, lo resterà all'infinito. Lo stato include anche il
    prossimo valore atteso, così la ripetizione garantisce che il ciclo sia di lunghezza pari.

    Analizzando l'input si vede che il programma trasmette all'infinito i bit (dal meno
    significativo) di a + 11 * 231; la simulazione evita però di dipendere da questa analisi.
    """
    computer = Computer(program, a=initial_a)
    seen_states = set()
    expected = 0
    for value in computer.outputs():
        if value != expected:
            return False
        expected = 1 - expected
        state = (computer.state(), expected)
        if state in seen_states:
            return True
        seen_states.add(state)
    return False  # il programma è terminato: il segnale non è infinito


def part1(program):
    return next(a for a in count(1) if produces_clock_signal(program, a))


if __name__ == "__main__":
    program = parse_program(read_input(25, 2016))
    print("part1:", part1(program))
