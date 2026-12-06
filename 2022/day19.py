"""2022 Day 19: Not Enough Minerals - massimizzare i geodi costruendo robot secondo un progetto.

Ricerca in profondità in cui ogni passo sceglie *quale robot costruire dopo* (aspettando
i minuti necessari a raccogliere le risorse), invece di simulare minuto per minuto.
Potature:
- non serve avere più robot di un tipo di quante risorse di quel tipo si possano spendere
  in un minuto (si può costruire un solo robot al minuto);
- si abbandona un ramo se anche costruendo un robot per geodi ogni minuto rimanente
  non si supererebbe il migliore risultato trovato.
"""
import re
from math import prod

from aoc import read_input

EXAMPLE = """Blueprint 1: Each ore robot costs 4 ore. Each clay robot costs 2 ore. Each obsidian robot costs 3 ore and 14 clay. Each geode robot costs 2 ore and 7 obsidian.
Blueprint 2: Each ore robot costs 2 ore. Each clay robot costs 3 ore. Each obsidian robot costs 3 ore and 8 clay. Each geode robot costs 3 ore and 12 obsidian.
"""

ORE, CLAY, OBSIDIAN, GEODE = range(4)


def parse(text):
    """Ogni progetto diventa (id, costi), dove costi[robot] = (minerale, argilla, ossidiana)."""
    blueprints = []
    for line in text.strip().splitlines():
        (blueprint_id, ore_ore, clay_ore, obsidian_ore, obsidian_clay,
         geode_ore, geode_obsidian) = map(int, re.findall(r"\d+", line))
        costs = [
            (ore_ore, 0, 0),
            (clay_ore, 0, 0),
            (obsidian_ore, obsidian_clay, 0),
            (geode_ore, 0, geode_obsidian),
        ]
        blueprints.append((blueprint_id, costs))
    return blueprints


def minutes_to_afford(cost, resources, robots):
    """Minuti di attesa prima di poter iniziare a costruire, o None se impossibile."""
    wait = 0
    for kind in (ORE, CLAY, OBSIDIAN):
        missing = cost[kind] - resources[kind]
        if missing > 0:
            if robots[kind] == 0:
                return None
            wait = max(wait, -(-missing // robots[kind]))  # divisione per eccesso
    return wait


def max_geodes(costs, total_minutes):
    max_useful_robots = [
        max(cost[ORE] for cost in costs),
        costs[OBSIDIAN][CLAY],
        costs[GEODE][OBSIDIAN],
    ]
    best = 0

    def search(minutes_left, robots, resources, geodes):
        nonlocal best
        best = max(best, geodes)
        # Limite superiore: un nuovo robot per geodi in ogni minuto rimanente.
        if geodes + minutes_left * (minutes_left - 1) // 2 <= best:
            return
        for robot in (GEODE, OBSIDIAN, CLAY, ORE):
            if robot != GEODE and robots[robot] >= max_useful_robots[robot]:
                continue
            wait = minutes_to_afford(costs[robot], resources, robots)
            if wait is None or wait + 1 >= minutes_left:
                continue
            elapsed = wait + 1  # attesa + minuto di costruzione
            new_resources = tuple(
                resources[kind] + robots[kind] * elapsed - costs[robot][kind]
                for kind in (ORE, CLAY, OBSIDIAN)
            )
            remaining = minutes_left - elapsed
            if robot == GEODE:
                # Il robot per geodi produrrà un geode per ogni minuto rimanente.
                search(remaining, robots, new_resources, geodes + remaining)
            else:
                new_robots = list(robots)
                new_robots[robot] += 1
                search(remaining, tuple(new_robots), new_resources, geodes)

    search(total_minutes, (1, 0, 0), (0, 0, 0), 0)
    return best


def part1(blueprints):
    return sum(blueprint_id * max_geodes(costs, 24) for blueprint_id, costs in blueprints)


def part2(blueprints):
    return prod(max_geodes(costs, 32) for _, costs in blueprints[:3])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 33
    assert [max_geodes(costs, 32) for _, costs in parse(EXAMPLE)] == [56, 62]
    data = parse(read_input(19, 2022))
    print("part1:", part1(data))
    print("part2:", part2(data))
