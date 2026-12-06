"""2019 Day 12: The N-Body Problem - simulazione delle lune di Giove.

Parte 2: i tre assi x, y, z evolvono in modo indipendente (gravità e velocità di
un asse dipendono solo da quell'asse). Si trova il periodo di ciascun asse e la
risposta è il loro minimo comune multiplo.
La simulazione è reversibile (da uno stato si ricava univocamente il precedente),
quindi il primo stato ripetuto è proprio quello iniziale: basta cercare il ritorno
allo stato iniziale.
"""
import math
import re

from aoc import read_input

EXAMPLE1 = "<x=-1, y=0, z=2>\n<x=2, y=-10, z=-7>\n<x=4, y=-8, z=8>\n<x=3, y=5, z=-1>\n"
EXAMPLE2 = "<x=-8, y=-10, z=0>\n<x=5, y=5, z=10>\n<x=2, y=-7, z=3>\n<x=9, y=-8, z=-3>\n"


def parse(text):
    """Restituisce le posizioni iniziali come lista di [x, y, z]."""
    return [list(map(int, re.findall(r"-?\d+", line))) for line in text.strip().splitlines()]


def step_axis(positions, velocities):
    """Un passo di simulazione su un solo asse (liste modificate sul posto)."""
    for i, p in enumerate(positions):
        for other in positions:
            velocities[i] += (other > p) - (other < p)
    for i in range(len(positions)):
        positions[i] += velocities[i]


def simulate(moons, steps):
    """Restituisce (posizioni, velocità) per asse dopo il numero di passi indicato."""
    positions = [[moon[axis] for moon in moons] for axis in range(3)]
    velocities = [[0] * len(moons) for _ in range(3)]
    for axis in range(3):
        for _ in range(steps):
            step_axis(positions[axis], velocities[axis])
    return positions, velocities


def total_energy(moons, steps):
    positions, velocities = simulate(moons, steps)
    total = 0
    for moon in range(len(moons)):
        potential = sum(abs(positions[axis][moon]) for axis in range(3))
        kinetic = sum(abs(velocities[axis][moon]) for axis in range(3))
        total += potential * kinetic
    return total


def axis_period(initial_positions):
    """Passi necessari perché un asse torni allo stato iniziale."""
    positions = list(initial_positions)
    velocities = [0] * len(positions)
    steps = 0
    while True:
        step_axis(positions, velocities)
        steps += 1
        if positions == initial_positions and not any(velocities):
            return steps


def part1(moons):
    return total_energy(moons, 1000)


def part2(moons):
    periods = [axis_period([moon[axis] for moon in moons]) for axis in range(3)]
    return math.lcm(*periods)


if __name__ == "__main__":
    assert total_energy(parse(EXAMPLE1), 10) == 179
    assert total_energy(parse(EXAMPLE2), 100) == 1940
    assert part2(parse(EXAMPLE1)) == 2772
    assert part2(parse(EXAMPLE2)) == 4686774924
    data = parse(read_input(12, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
