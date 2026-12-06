"""2019 Day 9: Sensor Boost - Intcode completo (modo relativo, memoria estesa, interi grandi)."""
from aoc import read_input

from .intcode import Intcode, parse_program

QUINE = "109,1,204,-1,1001,100,1,100,1008,100,16,101,1006,101,0,99"
TEST_MODE, SENSOR_BOOST_MODE = 1, 2


def boost(program, mode):
    outputs = Intcode(program, inputs=[mode]).run()
    assert len(outputs) == 1, f"opcode malfunzionanti segnalati: {outputs}"
    return outputs[0]


def part1(program):
    return boost(program, TEST_MODE)


def part2(program):
    return boost(program, SENSOR_BOOST_MODE)


if __name__ == "__main__":
    assert Intcode(parse_program(QUINE)).run() == parse_program(QUINE)
    assert len(str(Intcode(parse_program("1102,34915192,34915192,7,4,7,99,0")).run()[0])) == 16
    assert Intcode(parse_program("104,1125899906842624,99")).run() == [1125899906842624]
    data = parse_program(read_input(9, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
