"""2024 Day 23: LAN Party - triangoli e clique massima in un grafo di computer."""
from collections import defaultdict

from aoc import read_input

EXAMPLE = """kh-tc qp-kh de-cg ka-co yn-aq qp-ub cg-tb vc-aq tb-ka wh-tc yn-cg kh-ub ta-co de-co tc-td
tb-wq wh-td ta-ka td-qp aq-cg wq-ub ub-vc de-ta wq-aq wq-vc wh-yn ka-de kh-ta co-tc wh-qp tb-vc td-yn
"""


def parse(text):
    """Grafo come dizionario nodo -> insieme dei vicini."""
    neighbours = defaultdict(set)
    for link in text.split():
        a, b = link.split("-")
        neighbours[a].add(b)
        neighbours[b].add(a)
    return neighbours


def triangles(neighbours):
    """Tutti i triangoli, ciascuno come tupla ordinata (a < b < c) per non contarlo più volte."""
    found = []
    for a in neighbours:
        for b in neighbours[a]:
            if b <= a:
                continue
            for c in neighbours[a] & neighbours[b]:
                if c > b:
                    found.append((a, b, c))
    return found


def part1(neighbours):
    return sum(any(n.startswith("t") for n in t) for t in triangles(neighbours))


def maximal_cliques(neighbours, clique, candidates, excluded):
    """Algoritmo di Bron-Kerbosch (con pivot): genera tutte le clique massimali.
    clique: clique corrente; candidates: nodi che possono estenderla;
    excluded: nodi già esplorati che la estenderebbero (evitano duplicati)."""
    if not candidates and not excluded:
        yield clique
        return
    pivot = max(candidates | excluded, key=lambda n: len(neighbours[n] & candidates))
    for node in list(candidates - neighbours[pivot]):
        yield from maximal_cliques(
            neighbours, clique | {node}, candidates & neighbours[node], excluded & neighbours[node]
        )
        candidates = candidates - {node}
        excluded = excluded | {node}


def part2(neighbours):
    largest = max(maximal_cliques(neighbours, set(), set(neighbours), set()), key=len)
    return ",".join(sorted(largest))


if __name__ == "__main__":
    assert len(triangles(parse(EXAMPLE))) == 12
    assert part1(parse(EXAMPLE)) == 7
    assert part2(parse(EXAMPLE)) == "co,de,ka,ta"
    data = parse(read_input(23, 2024))
    print("part1:", part1(data))
    print("part2:", part2(data))
