"""2015 Day 7: Some Assembly Required - circuito di porte logiche a 16 bit."""
from functools import cache

from aoc import read_input

EXAMPLE = """123 -> x
456 -> y
x AND y -> d
x OR y -> e
x LSHIFT 2 -> f
y RSHIFT 2 -> g
NOT x -> h
NOT y -> i
"""

MASK = 0xFFFF  # i segnali sono interi senza segno a 16 bit


def parse(text):
    """Dizionario filo -> espressione che lo alimenta (lista di token, es. ['x', 'AND', 'y'])."""
    circuit = {}
    for line in text.strip().splitlines():
        expression, wire = line.split(" -> ")
        circuit[wire] = expression.split()
    return circuit


def make_evaluator(circuit):
    """Restituisce una funzione che calcola il segnale di un filo.

    I fili possono essere definiti in qualsiasi ordine: si valuta ricorsivamente
    a partire dal filo richiesto, memorizzando i risultati per non ricalcolarli.
    """

    @cache
    def signal(wire):
        return evaluate(circuit[wire])

    def value(operand):
        return int(operand) if operand.isdigit() else signal(operand)

    def evaluate(tokens):
        if len(tokens) == 1:
            return value(tokens[0])
        if len(tokens) == 2:  # NOT x
            return ~value(tokens[1]) & MASK
        left, operator, right = tokens
        if operator == "AND":
            return value(left) & value(right)
        if operator == "OR":
            return value(left) | value(right)
        if operator == "LSHIFT":
            return (value(left) << value(right)) & MASK
        if operator == "RSHIFT":
            return value(left) >> value(right)
        raise ValueError(f"operatore sconosciuto: {operator}")

    return signal


def part1(circuit):
    return make_evaluator(circuit)("a")


def part2(circuit):
    """Il segnale di "a" viene forzato sul filo "b" e il circuito ricalcolato da zero."""
    overridden = dict(circuit)
    overridden["b"] = [str(part1(circuit))]
    return make_evaluator(overridden)("a")


if __name__ == "__main__":
    signal = make_evaluator(parse(EXAMPLE))
    expected = {"d": 72, "e": 507, "f": 492, "g": 114, "h": 65412, "i": 65079, "x": 123, "y": 456}
    assert {wire: signal(wire) for wire in expected} == expected
    data = parse(read_input(7, 2015))
    print("part1:", part1(data))
    print("part2:", part2(data))
