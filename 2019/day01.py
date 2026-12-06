"""2019 Day 1: The Tyranny of the Rocket Equation - carburante per i moduli."""
from aoc import read_input


def parse(text):
    return [int(line) for line in text.split()]


def fuel_for(mass):
    return mass // 3 - 2


def total_fuel_for(mass):
    """Carburante del modulo più il carburante per il carburante stesso, finché è positivo."""
    total = 0
    fuel = fuel_for(mass)
    while fuel > 0:
        total += fuel
        fuel = fuel_for(fuel)
    return total


def part1(masses):
    return sum(fuel_for(m) for m in masses)


def part2(masses):
    return sum(total_fuel_for(m) for m in masses)


if __name__ == "__main__":
    assert [fuel_for(m) for m in (12, 14, 1969, 100756)] == [2, 2, 654, 33583]
    assert [total_fuel_for(m) for m in (14, 1969, 100756)] == [2, 966, 50346]
    data = parse(read_input(1, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
