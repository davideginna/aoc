"""2019 Day 2: 1202 Program Alarm - primo interprete Intcode (somma e prodotto)."""
from aoc import read_input

from .intcode import Intcode, parse_program

EXAMPLE = "1,9,10,3,2,3,11,0,99,30,40,50"
TARGET_OUTPUT = 19690720


def run_with(program, noun, verb):
    """Esegue il programma con noun/verb negli indirizzi 1 e 2; restituisce l'indirizzo 0."""
    computer = Intcode(program)
    computer.memory[1] = noun
    computer.memory[2] = verb
    computer.run()
    return computer.memory[0]


def part1(program):
    return run_with(program, 12, 2)


def part2(program):
    """Ricerca esaustiva: noun e verb sono compresi tra 0 e 99 (10000 combinazioni)."""
    for noun in range(100):
        for verb in range(100):
            if run_with(program, noun, verb) == TARGET_OUTPUT:
                return 100 * noun + verb
    raise ValueError("nessuna combinazione trovata")


if __name__ == "__main__":
    example = Intcode(parse_program(EXAMPLE))
    example.run()
    assert example.memory[0] == 3500
    data = parse_program(read_input(2, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
