"""2019 Day 14: Space Stoichiometry - ORE necessario per produrre FUEL tramite reazioni.

Ogni sostanza (tranne ORE) è prodotta da esattamente una reazione. Si parte dal fabbisogno
di FUEL e si "smontano" le richieste in ordine topologico inverso: una sostanza viene
espansa solo quando tutte le sostanze che la consumano sono già state espanse, così il suo
fabbisogno totale è noto e si eseguono le reazioni il numero minimo di volte (con gli avanzi
calcolati una volta sola).

Parte 2: l'ORE necessario cresce in modo monotono con il FUEL richiesto, quindi si cerca
con una ricerca binaria il massimo FUEL producibile con un trilione di ORE.
"""
from math import ceil

from aoc import read_input

EXAMPLE_SIMPLE = """10 ORE => 10 A
1 ORE => 1 B
7 A, 1 B => 1 C
7 A, 1 C => 1 D
7 A, 1 D => 1 E
7 A, 1 E => 1 FUEL
"""

EXAMPLE_LARGE = """157 ORE => 5 NZVS
165 ORE => 6 DCFZ
44 XJWVT, 5 KHKGT, 1 QDVJ, 29 NZVS, 9 GPVTF, 48 HKGWZ => 1 FUEL
12 HKGWZ, 1 GPVTF, 8 PSHF => 9 QDVJ
179 ORE => 7 PSHF
177 ORE => 5 HKGWZ
7 DCFZ, 7 PSHF => 2 XJWVT
165 ORE => 2 GPVTF
3 DCFZ, 7 NZVS, 5 HKGWZ, 10 PSHF => 8 KHKGT
"""


def parse_term(term):
    amount, name = term.split()
    return name, int(amount)


def parse(text):
    """Restituisce {prodotto: (quantità prodotta, [(ingrediente, quantità), ...])}."""
    reactions = {}
    for line in text.strip().splitlines():
        inputs, output = line.split(" => ")
        product, produced = parse_term(output)
        reactions[product] = (produced, [parse_term(t) for t in inputs.split(", ")])
    return reactions


def topological_order(reactions):
    """Ordine delle sostanze da FUEL verso ORE: ogni sostanza compare dopo
    tutte quelle che la usano come ingrediente."""
    consumers = {name: 0 for name in reactions}
    consumers["ORE"] = 0
    for _, ingredients in reactions.values():
        for name, _ in ingredients:
            consumers[name] += 1
    order = []
    ready = ["FUEL"]
    while ready:
        name = ready.pop()
        order.append(name)
        if name == "ORE":
            continue
        for ingredient, _ in reactions[name][1]:
            consumers[ingredient] -= 1
            if consumers[ingredient] == 0:
                ready.append(ingredient)
    return order


def ore_needed(reactions, fuel):
    need = {"FUEL": fuel}
    for name in topological_order(reactions):
        if name == "ORE":
            break
        produced, ingredients = reactions[name]
        times = ceil(need.get(name, 0) / produced)
        for ingredient, amount in ingredients:
            need[ingredient] = need.get(ingredient, 0) + times * amount
    return need.get("ORE", 0)


def part1(reactions):
    return ore_needed(reactions, 1)


ORE_IN_CARGO = 1_000_000_000_000


def part2(reactions):
    """Ricerca binaria sul massimo FUEL con ore_needed(FUEL) <= ORE_IN_CARGO."""
    low = ORE_IN_CARGO // ore_needed(reactions, 1)  # sicuramente producibile
    high = 2 * low + 1
    while ore_needed(reactions, high) <= ORE_IN_CARGO:
        high *= 2
    # invariante: low è producibile, high no
    while high - low > 1:
        middle = (low + high) // 2
        if ore_needed(reactions, middle) <= ORE_IN_CARGO:
            low = middle
        else:
            high = middle
    return low


if __name__ == "__main__":
    assert part1(parse(EXAMPLE_SIMPLE)) == 31
    assert part1(parse(EXAMPLE_LARGE)) == 13312
    assert part2(parse(EXAMPLE_LARGE)) == 82892753
    data = parse(read_input(14, 2019))
    print("part1:", part1(data))
    print("part2:", part2(data))
