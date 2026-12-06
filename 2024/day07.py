"""2024 Day 7: Bridge Repair - inserire operatori tra i numeri per ottenere il risultato."""
from aoc import read_input

EXAMPLE = """190: 10 19
3267: 81 40 27
83: 17 5
156: 15 6
7290: 6 8 6 15
161011: 16 10 13
192: 17 8 14
21037: 9 7 18 13
292: 11 6 16 20
"""


def parse(text):
    equations = []
    for line in text.strip().splitlines():
        target, numbers = line.split(":")
        equations.append((int(target), list(map(int, numbers.split()))))
    return equations


def can_reach(target, numbers, operators):
    """Valuta da sinistra a destra tutte le combinazioni di operatori.
    I valori intermedi non decrescono mai (operandi positivi), quindi si scartano quelli oltre il target."""
    values = {numbers[0]}
    for number in numbers[1:]:
        values = {op(value, number) for value in values for op in operators}
        values = {value for value in values if value <= target}
    return target in values


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def concatenate(a, b):
    return int(f"{a}{b}")


def calibration_total(equations, operators):
    return sum(target for target, numbers in equations if can_reach(target, numbers, operators))


def part1(equations):
    return calibration_total(equations, [add, multiply])


def part2(equations):
    return calibration_total(equations, [add, multiply, concatenate])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 3749
    assert part2(parse(EXAMPLE)) == 11387
    data = parse(read_input(7, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
