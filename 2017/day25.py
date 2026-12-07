"""2017 Day 25: The Halting Problem - simulare una macchina di Turing descritta in prosa."""
import re
from collections import defaultdict

from aoc import read_input

EXAMPLE = """Begin in state A.
Perform a diagnostic checksum after 6 steps.

In state A:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state B.
  If the current value is 1:
    - Write the value 0.
    - Move one slot to the left.
    - Continue with state B.

In state B:
  If the current value is 0:
    - Write the value 1.
    - Move one slot to the left.
    - Continue with state A.
  If the current value is 1:
    - Write the value 1.
    - Move one slot to the right.
    - Continue with state A.
"""


def parse(text):
    """Restituisce (stato iniziale, numero di passi, regole), dove
    regole[(stato, valore letto)] = (valore da scrivere, spostamento, stato successivo)."""
    header, *state_blocks = text.strip().split("\n\n")
    start_state = re.search(r"Begin in state (\w+)", header).group(1)
    steps = int(re.search(r"after (\d+) steps", header).group(1))
    rules = {}
    for block in state_blocks:
        state = re.search(r"In state (\w+):", block).group(1)
        # ogni blocco contiene due casi (valore 0 e valore 1) nello stesso ordine di campi
        cases = re.findall(
            r"current value is (\d):\s+- Write the value (\d)\.\s+"
            r"- Move one slot to the (left|right)\.\s+- Continue with state (\w+)\.",
            block,
        )
        for current, write, move, next_state in cases:
            rules[(state, int(current))] = (int(write), 1 if move == "right" else -1, next_state)
    return start_state, steps, rules


def part1(machine):
    state, steps, rules = machine
    tape = defaultdict(int)
    cursor = 0
    for _ in range(steps):
        write, move, state = rules[(state, tape[cursor])]
        tape[cursor] = write
        cursor += move
    return sum(tape.values())


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3
    data = parse(read_input(25, 2017))
    print("part1:", part1(data))
