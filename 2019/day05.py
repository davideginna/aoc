"""2019 Day 5: Sunny with a Chance of Asteroids - Intcode con I/O, modi e salti."""
from aoc import read_input

from .intcode import Intcode, parse_program

# Dal testo: restituisce 999 se l'input è < 8, 1000 se è 8, 1001 se è > 8.
EXAMPLE_COMPARE_TO_8 = (
    "3,21,1008,21,8,20,1005,20,22,107,8,21,20,1006,20,31,1106,0,36,98,0,0,1002,21,125,20,"
    "4,20,1105,1,46,104,999,1105,1,46,1101,1000,1,20,4,20,1105,1,46,98,99"
)
AIR_CONDITIONER_ID = 1
THERMAL_RADIATOR_ID = 5


def diagnostic_code(program, system_id):
    """Il programma stampa una serie di test (tutti 0 se va bene) e poi il codice finale."""
    outputs = Intcode(program, inputs=[system_id]).run()
    assert all(value == 0 for value in outputs[:-1]), f"test falliti: {outputs}"
    return outputs[-1]


def part1(program):
    return diagnostic_code(program, AIR_CONDITIONER_ID)


def part2(program):
    return diagnostic_code(program, THERMAL_RADIATOR_ID)


if __name__ == "__main__":
    assert Intcode(parse_program("1002,4,3,4,33")).run() == []  # modi misti, termina
    example = parse_program(EXAMPLE_COMPARE_TO_8)
    assert [Intcode(example, [n]).run() for n in (7, 8, 9)] == [[999], [1000], [1001]]
    data = parse_program(read_input(5, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
