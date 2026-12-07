"""2015 Day 24: It Hangs in the Balance - divisione dei pacchi in gruppi di peso uguale.

Il primo gruppo deve avere il minor numero di pacchi e, a parità, il minimo "entanglement quantistico"
(prodotto dei pesi). Si provano i gruppi in ordine di dimensione e, per ogni dimensione, in ordine di
entanglement; il primo per cui i pacchi rimanenti si possono dividere negli altri gruppi è la risposta.
"""
from itertools import combinations
from math import prod

from aoc import read_input

EXAMPLE = "1\n2\n3\n4\n5\n7\n8\n9\n10\n11\n"


def parse(text):
    return [int(line) for line in text.split()]


def can_split(weights, groups, target):
    """True se `weights` si può dividere in `groups` gruppi di peso `target` ciascuno."""
    if groups == 1:
        return sum(weights) == target
    for size in range(1, len(weights) + 1):
        for group in combinations(weights, size):
            if sum(group) == target:
                remaining = list(weights)
                for weight in group:
                    remaining.remove(weight)
                if can_split(remaining, groups - 1, target):
                    return True
    return False


def best_entanglement(weights, groups):
    target = sum(weights) // groups
    for size in range(1, len(weights) + 1):
        candidates = sorted(
            (prod(group), group) for group in combinations(weights, size) if sum(group) == target
        )
        for entanglement, group in candidates:
            remaining = [w for w in weights if w not in group]  # i pesi sono tutti distinti
            if can_split(remaining, groups - 1, target):
                return entanglement
    raise ValueError("nessuna divisione possibile")


def part1(weights):
    return best_entanglement(weights, 3)


def part2(weights):
    return best_entanglement(weights, 4)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 99
    assert part2(parse(EXAMPLE)) == 44
    data = parse(read_input(24, 2015))
    assert len(set(data)) == len(data), "la soluzione assume pesi tutti distinti"
    print("part1:", part1(data))
    print("part2:", part2(data))
