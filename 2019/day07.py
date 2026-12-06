"""2019 Day 7: Amplification Circuit - cinque amplificatori Intcode in serie e in retroazione."""
from itertools import permutations

from aoc import read_input

from .intcode import Intcode, parse_program

EXAMPLES_PART1 = [
    ("3,15,3,16,1002,16,10,16,1,16,15,15,4,15,99,0,0", 43210),
    ("3,23,3,24,1002,24,10,24,1002,23,-1,23,101,5,23,23,1,24,23,23,4,23,99,0,0", 54321),
    ("3,31,3,32,1002,32,10,32,1001,31,-2,31,1007,31,0,33,1002,33,7,33,1,33,31,31,1,32,31,31,"
     "4,31,99,0,0,0", 65210),
]
EXAMPLES_PART2 = [
    ("3,26,1001,26,-4,26,3,27,1002,27,2,27,1,27,26,27,4,27,1001,28,-1,28,1005,28,6,99,0,0,5",
     139629729),
    ("3,52,1001,52,-5,52,3,53,1,52,56,54,1007,54,5,55,1005,55,26,1001,54,-5,54,1105,1,12,1,53,"
     "54,53,1008,54,0,55,1001,55,1,55,2,53,55,53,4,53,1001,56,-1,56,1005,56,6,99,0,0,0,0,10",
     18216),
]


def feedback_signal(program, phases):
    """Ogni amplificatore riceve prima la propria fase, poi il segnale del precedente.
    L'uscita dell'ultimo torna al primo finché tutti terminano (con fasi 0-4 basta un giro)."""
    amplifiers = [Intcode(program, inputs=[phase]) for phase in phases]
    signal = 0
    while not amplifiers[-1].halted:
        for amplifier in amplifiers:
            signal = amplifier.run(inputs=[signal])[-1]
    return signal


def part1(program):
    return max(feedback_signal(program, phases) for phases in permutations(range(5)))


def part2(program):
    return max(feedback_signal(program, phases) for phases in permutations(range(5, 10)))


if __name__ == "__main__":
    for text, expected in EXAMPLES_PART1:
        assert part1(parse_program(text)) == expected
    for text, expected in EXAMPLES_PART2:
        assert part2(parse_program(text)) == expected
    data = parse_program(read_input(7, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
