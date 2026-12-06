"""2021 Day 14: Extended Polymerization - inserimenti ripetuti tra coppie di lettere.

La stringa raddoppia a ogni passo, quindi non si costruisce: si contano solo le coppie
adiacenti. Ogni coppia AB con regola AB -> C diventa le coppie AC e CB. Alla fine ogni
lettera è il primo elemento di una coppia, tranne l'ultima lettera del polimero (che non
cambia mai), aggiunta a parte.
"""
from collections import Counter

from aoc import read_input

EXAMPLE = """NNCB

CH -> B
HH -> N
CB -> H
NH -> C
HB -> C
HC -> B
HN -> C
NN -> C
BH -> H
NC -> B
NB -> B
BN -> B
BB -> N
BC -> B
CC -> N
CN -> C
"""


def parse(text):
    template, rules_block = text.strip().split("\n\n")
    rules = dict(line.split(" -> ") for line in rules_block.splitlines())
    return template, rules


def polymer_score(template, rules, steps):
    """Differenza tra la lettera più frequente e la meno frequente dopo `steps` passi."""
    pairs = Counter(a + b for a, b in zip(template, template[1:]))
    for _ in range(steps):
        new_pairs = Counter()
        for pair, count in pairs.items():
            inserted = rules[pair]
            new_pairs[pair[0] + inserted] += count
            new_pairs[inserted + pair[1]] += count
        pairs = new_pairs
    letters = Counter({template[-1]: 1})
    for pair, count in pairs.items():
        letters[pair[0]] += count
    return max(letters.values()) - min(letters.values())


def part1(data):
    return polymer_score(*data, steps=10)


def part2(data):
    return polymer_score(*data, steps=40)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 1588
    assert part2(parse(EXAMPLE)) == 2188189693529
    data = parse(read_input(14, 2021))
    print("part1:", part1(data))
    print("part2:", part2(data))
