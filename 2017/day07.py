"""2017 Day 7: Recursive Circus - albero di programmi, radice e nodo con peso sbagliato."""
import re
from collections import Counter

from aoc import read_input

EXAMPLE = """pbga (66)
xhth (57)
ebii (61)
havc (66)
ktlj (57)
fwft (72) -> ktlj, cntj, xhth
qoyq (66)
padx (45) -> pbga, havc, qoyq
tknk (41) -> ugml, padx, fwft
jptl (61)
ugml (68) -> gyxo, ebii, jptl
gyxo (61)
cntj (57)
"""


def parse(text):
    """Restituisce (pesi, figli): due dizionari indicizzati per nome del programma."""
    weights, children = {}, {}
    for line in text.strip().splitlines():
        name, weight, *kids = re.findall(r"\w+", line)
        weights[name] = int(weight)
        children[name] = kids
    return weights, children


def find_root(children):
    """La radice è l'unico programma che non compare come figlio di nessuno."""
    all_children = {kid for kids in children.values() for kid in kids}
    return next(name for name in children if name not in all_children)


def part1(data):
    _, children = data
    return find_root(children)


def tower_weight(name, weights, children):
    """Peso del programma più quello di tutti i programmi sopra di lui."""
    return weights[name] + sum(tower_weight(kid, weights, children) for kid in children[name])


def corrected_weight(weights, children):
    """Trova l'unico programma con il peso sbagliato e restituisce il peso corretto.

    Si parte dalla radice: se i sotto-alberi dei figli non pesano tutti uguale, si scende
    in quello con il peso "fuori dal coro". Quando i figli del nodo corrente sono bilanciati,
    il colpevole è il nodo corrente stesso, e va corretto della differenza con i fratelli.
    Ipotesi (vera per il testo e l'input): un disco sbilanciato regge almeno 3 sotto-torri,
    così il valore anomalo è identificabile come quello che compare una volta sola.
    """
    name = find_root(children)
    difference = 0  # quanto il sotto-albero corrente pesa più dei fratelli
    while True:
        kid_weights = {kid: tower_weight(kid, weights, children) for kid in children[name]}
        counts = Counter(kid_weights.values())
        if len(counts) <= 1:
            return weights[name] - difference
        expected = counts.most_common(1)[0][0]
        name = next(kid for kid, weight in kid_weights.items() if weight != expected)
        difference = kid_weights[name] - expected


def part2(data):
    weights, children = data
    return corrected_weight(weights, children)


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == "tknk"
    assert part2(parse(EXAMPLE)) == 60
    data = parse(read_input(7, 2017))
    print("part1:", part1(data))
    print("part2:", part2(data))
