"""2016 Day 11: Radioisotope Thermoelectric Generators - portare tutto al quarto piano con l'ascensore."""
import re
from collections import deque
from itertools import combinations

from aoc import read_input

EXAMPLE = """The first floor contains a hydrogen-compatible microchip and a lithium-compatible microchip.
The second floor contains a hydrogen generator.
The third floor contains a lithium generator.
The fourth floor contains nothing relevant.
"""

TOP_FLOOR = 3
GENERATOR = re.compile(r"(\w+) generator")
MICROCHIP = re.compile(r"(\w+)-compatible microchip")


def parse(text):
    """Restituisce la lista delle coppie (piano del generatore, piano del microchip), piani da 0."""
    generator_floor, microchip_floor = {}, {}
    for floor, line in enumerate(text.strip().splitlines()):
        for element in GENERATOR.findall(line):
            generator_floor[element] = floor
        for element in MICROCHIP.findall(line):
            microchip_floor[element] = floor
    return [(generator_floor[element], microchip_floor[element]) for element in generator_floor]


def is_safe(pairs):
    """Un microchip lontano dal suo generatore non può stare su un piano con altri generatori."""
    floors_with_generators = {generator for generator, _ in pairs}
    return all(chip == generator or chip not in floors_with_generators for generator, chip in pairs)


def canonical(elevator, pairs):
    """Gli elementi sono intercambiabili: conta solo l'insieme delle coppie (generatore, chip).
    Ordinare le coppie riduce enormemente il numero di stati distinti della BFS."""
    return elevator, tuple(sorted(pairs))


def next_states(elevator, pairs):
    """Tutti gli stati sicuri ottenibili spostando 1 o 2 oggetti con l'ascensore di un piano.
    Ogni oggetto è indicato da (indice della coppia, 0 = generatore / 1 = microchip)."""
    items_here = [(index, kind) for index, pair in enumerate(pairs)
                  for kind in (0, 1) if pair[kind] == elevator]
    loads = [[item] for item in items_here] + [list(two) for two in combinations(items_here, 2)]
    for new_elevator in (elevator - 1, elevator + 1):
        if not 0 <= new_elevator <= TOP_FLOOR:
            continue
        for load in loads:
            new_pairs = [list(pair) for pair in pairs]
            for index, kind in load:
                new_pairs[index][kind] = new_elevator
            new_pairs = [tuple(pair) for pair in new_pairs]
            if is_safe(new_pairs):
                yield canonical(new_elevator, new_pairs)


def fewest_steps(pairs):
    """BFS sugli stati (piano dell'ascensore, coppie ordinate); l'ascensore parte dal piano 0."""
    start = canonical(0, pairs)
    goal = canonical(TOP_FLOOR, [(TOP_FLOOR, TOP_FLOOR)] * len(pairs))
    distance = {start: 0}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        if state == goal:
            return distance[state]
        for new_state in next_states(*state):
            if new_state not in distance:
                distance[new_state] = distance[state] + 1
                queue.append(new_state)
    raise ValueError("obiettivo irraggiungibile")


def part1(pairs):
    return fewest_steps(pairs)


def part2(pairs):
    """Due coppie in più (elerium e dilithium), con generatore e microchip al primo piano."""
    return fewest_steps(pairs + [(0, 0), (0, 0)])


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 11
    pairs = parse(read_input(11, 2016))
    print("part1:", part1(pairs))
    print("part2:", part2(pairs))
