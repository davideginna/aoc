"""2016 Day 12: Leonardo's Monorail - eseguire un programma assembunny."""
from aoc import read_input

from .assembunny import Computer, parse_program

EXAMPLE = "cpy 41 a\ninc a\ninc a\ndec a\njnz a 2\ndec a\n"


def part1(program):
    return Computer(program).run()["a"]


def part2(program):
    """Con c = 1 il programma calcola un numero di Fibonacci più grande: senza la scorciatoia
    per i cicli di somma (vedi assembunny.py) richiederebbe decine di milioni di istruzioni."""
    return Computer(program, c=1).run()["a"]


if __name__ == "__main__":
    assert part1(parse_program(EXAMPLE)) == 42
    program = parse_program(read_input(12, 2016))
    print("part1:", part1(program))
    print("part2:", part2(program))
