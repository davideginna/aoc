"""2021 Day 12: Passage Pathing - conteggio dei percorsi in un grafo di grotte.

Le grotte piccole (minuscole) si visitano al massimo una volta; nella parte 2 una sola di
esse può essere visitata due volte. Il conteggio è una ricerca in profondità ricorsiva:
funziona perché il testo implica che due grotte grandi non siano mai collegate tra loro
(altrimenti i percorsi sarebbero infiniti).
"""
from collections import defaultdict

from aoc import read_input

EXAMPLE = """start-A
start-b
A-c
A-b
b-d
A-end
b-end
"""

LARGER_EXAMPLE = """fs-end
he-DX
fs-he
start-DX
pj-DX
end-zg
zg-sl
zg-pj
pj-he
RW-he
fs-DX
pj-RW
zg-RW
start-pj
he-WI
zg-he
pj-fs
start-RW
"""


def parse(text):
    """Lista di adiacenza (grafo non orientato)."""
    graph = defaultdict(list)
    for line in text.split():
        a, b = line.split("-")
        graph[a].append(b)
        graph[b].append(a)
    return graph


def count_paths(graph, cave, visited_small, can_revisit):
    """Numero di percorsi da `cave` a "end".
    `can_revisit`: True se è ancora possibile visitare una grotta piccola una seconda volta."""
    if cave == "end":
        return 1
    total = 0
    for nxt in graph[cave]:
        if nxt == "start":
            continue
        if nxt.isupper() or nxt not in visited_small:
            total += count_paths(graph, nxt, visited_small | {nxt}, can_revisit)
        elif can_revisit:
            total += count_paths(graph, nxt, visited_small, False)
    return total


def part1(graph):
    return count_paths(graph, "start", frozenset(), can_revisit=False)


def part2(graph):
    return count_paths(graph, "start", frozenset(), can_revisit=True)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 10
    assert part1(parse(LARGER_EXAMPLE)) == 226
    assert part2(parse(EXAMPLE)) == 36
    assert part2(parse(LARGER_EXAMPLE)) == 3509
    data = parse(read_input(12, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
