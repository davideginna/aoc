"""2019 Day 6: Universal Orbit Map - albero delle orbite.

Ogni oggetto orbita attorno a un solo genitore: l'input è un albero con radice COM,
rappresentato come dizionario {figlio: genitore}.
"""
from aoc import read_input

EXAMPLE = "COM)B\nB)C\nC)D\nD)E\nE)F\nB)G\nG)H\nD)I\nE)J\nJ)K\nK)L\n"
EXAMPLE2 = EXAMPLE + "K)YOU\nI)SAN\n"


def parse(text):
    parent_of = {}
    for line in text.split():
        center, satellite = line.split(")")
        parent_of[satellite] = center
    return parent_of


def ancestors(parent_of, obj):
    """Lista dei genitori di obj, dal più vicino fino a COM."""
    chain = []
    while obj in parent_of:
        obj = parent_of[obj]
        chain.append(obj)
    return chain


def part1(parent_of):
    # Orbite dirette + indirette = numero totale di antenati di ogni oggetto.
    return sum(len(ancestors(parent_of, obj)) for obj in parent_of)


def part2(parent_of):
    """Trasferimenti tra l'oggetto orbitato da YOU e quello orbitato da SAN:
    si sale fino al primo antenato comune e si ridiscende."""
    you_chain = ancestors(parent_of, "YOU")
    san_chain = ancestors(parent_of, "SAN")
    san_distance = {obj: i for i, obj in enumerate(san_chain)}
    for you_distance, obj in enumerate(you_chain):
        if obj in san_distance:
            return you_distance + san_distance[obj]
    raise ValueError("YOU e SAN non hanno antenati comuni")


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 42
    assert part2(parse(EXAMPLE2)) == 4
    data = parse(read_input(6, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
