"""2015 Day 23: Opening the Turing Lock - interprete di un piccolo linguaggio a due registri."""
from aoc import read_input

EXAMPLE = "inc a\njio a, +2\ntpl a\ninc a\n"


def parse(text):
    """Ogni istruzione diventa (operazione, lista di argomenti)."""
    program = []
    for line in text.strip().splitlines():
        operation, rest = line.split(" ", 1)
        program.append((operation, [arg.strip() for arg in rest.split(",")]))
    return program


def run(program, a=0):
    registers = {"a": a, "b": 0}
    pc = 0
    while 0 <= pc < len(program):
        operation, args = program[pc]
        if operation == "hlf":
            registers[args[0]] //= 2
        elif operation == "tpl":
            registers[args[0]] *= 3
        elif operation == "inc":
            registers[args[0]] += 1
        elif operation == "jmp":
            pc += int(args[0])
            continue
        elif operation == "jie" and registers[args[0]] % 2 == 0:
            pc += int(args[1])
            continue
        elif operation == "jio" and registers[args[0]] == 1:  # "jump if one", non "if odd"
            pc += int(args[1])
            continue
        pc += 1
    return registers


def part1(program):
    return run(program)["b"]


def part2(program):
    return run(program, a=1)["b"]


if __name__ == "__main__":
    assert run(parse(EXAMPLE))["a"] == 2
    data = parse(read_input(23, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
