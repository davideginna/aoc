"""2024 Day 13: Claw Contraption - sistemi lineari 2x2 risolti con la regola di Cramer.

Ogni macchina dà il sistema  a*ax + b*bx = px,  a*ay + b*by = py.
Se il determinante è non nullo la soluzione è unica: basta verificare che sia
intera e non negativa. (Nell'input reale nessun determinante è nullo; in quel
caso la funzione considera il premio non vincibile.)
"""
import re

from aoc import read_input

EXAMPLE = """Button A: X+94, Y+34
Button B: X+22, Y+67
Prize: X=8400, Y=5400

Button A: X+26, Y+66
Button B: X+67, Y+21
Prize: X=12748, Y=12176

Button A: X+17, Y+86
Button B: X+84, Y+37
Prize: X=7870, Y=6450

Button A: X+69, Y+23
Button B: X+27, Y+71
Prize: X=18641, Y=10279
"""

COST_A = 3
COST_B = 1


def parse(text):
    """Una tupla (ax, ay, bx, by, px, py) per ogni macchina."""
    machines = []
    for block in text.strip().split("\n\n"):
        machines.append(tuple(map(int, re.findall(r"\d+", block))))
    return machines


def cheapest_cost(ax, ay, bx, by, px, py):
    """Costo minimo per vincere il premio, oppure 0 se non è raggiungibile."""
    determinant = ax * by - ay * bx
    if determinant == 0:
        return 0
    a_numerator = px * by - py * bx
    b_numerator = ax * py - ay * px
    if a_numerator % determinant or b_numerator % determinant:
        return 0
    a_presses = a_numerator // determinant
    b_presses = b_numerator // determinant
    if a_presses < 0 or b_presses < 0:
        return 0
    return COST_A * a_presses + COST_B * b_presses


PRIZE_OFFSET = 10_000_000_000_000


def part1(machines):
    return sum(cheapest_cost(*machine) for machine in machines)


def corrected(machine):
    """La macchina con il premio spostato di PRIZE_OFFSET su entrambi gli assi."""
    ax, ay, bx, by, px, py = machine
    return ax, ay, bx, by, px + PRIZE_OFFSET, py + PRIZE_OFFSET


def part2(machines):
    return sum(cheapest_cost(*corrected(machine)) for machine in machines)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 480
    # Il testo della parte 2 non dà il totale: dice solo che vincono la 2ª e la 4ª macchina.
    example_wins = [cheapest_cost(*corrected(m)) > 0 for m in parse(EXAMPLE)]
    assert example_wins == [False, True, False, True]
    data = parse(read_input(13, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
