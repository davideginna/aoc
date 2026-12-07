"""2017 Day 12: Digital Plumber - componenti connesse di un grafo non orientato."""
from aoc import read_input

EXAMPLE = """0 <-> 2
1 <-> 1
2 <-> 0, 3, 4
3 <-> 2, 4
4 <-> 2, 3, 6
5 <-> 6
6 <-> 4, 5
"""


def parse(text):
    """Restituisce il grafo come dizionario programma -> lista di vicini."""
    graph = {}
    for line in text.strip().splitlines():
        program, neighbours = line.split(" <-> ")
        graph[int(program)] = [int(n) for n in neighbours.split(", ")]
    return graph


def component(graph, start):
    """Insieme dei programmi raggiungibili da `start` (visita in profondità)."""
    seen = {start}
    to_visit = [start]
    while to_visit:
        program = to_visit.pop()
        for neighbour in graph[program]:
            if neighbour not in seen:
                seen.add(neighbour)
                to_visit.append(neighbour)
    return seen


def part1(graph):
    return len(component(graph, 0))


def part2(graph):
    """Conta i gruppi: ogni programma non ancora visto apre un nuovo gruppo."""
    seen = set()
    groups = 0
    for program in graph:
        if program not in seen:
            seen |= component(graph, program)
            groups += 1
    return groups


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 6
    assert part2(parse(EXAMPLE)) == 2
    data = parse(read_input(12, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
