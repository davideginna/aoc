"""2016 Day 23: Safe Cracking - assembunny con l'istruzione tgl che modifica il programma."""
from aoc import read_input

from .assembunny import Computer, parse_program

EXAMPLE = "cpy 2 a\ntgl a\ntgl a\ntgl a\ncpy 1 a\ndec a\ndec a\n"


def part1(program):
    return Computer(program, a=7).run()["a"]


def part2(program):
    """Analisi del mio input: le prime 16 istruzioni calcolano a! con un doppio ciclo
    di moltiplicazione (a * (a-1) * ... * 1), e a ogni giro `tgl c` modifica una delle
    istruzioni finali; quando c arriva a 2 il salto all'indietro diventa `cpy` e il
    programma prosegue nella coda, che (una volta commutata) somma 74 * 88 ad a.
    Risultato: a = 12! + 74 * 88 (con a = 7 dà 7! + 6512 = 11552, la risposta della parte 1).

    Eseguito istruzione per istruzione richiederebbe miliardi di passi; l'interprete in
    assembunny.py riconosce i cicli di somma e moltiplicazione e li esegue in un colpo solo,
    quindi basta far girare il programma con a = 12.
    """
    return Computer(program, a=12).run()["a"]


if __name__ == "__main__":
    assert Computer(parse_program(EXAMPLE)).run()["a"] == 3
    program = parse_program(read_input(23, 2016))
    print("part1:", part1(program))
    print("part2:", part2(program))
