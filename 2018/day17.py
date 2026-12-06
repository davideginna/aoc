"""2018 Day 17: Reservoir Research - acqua che cade e riempie i bacini di argilla.

L'acqua viene simulata con una ricorsione: una cella d'acqua prima cade verso il
basso; se sotto trova un appoggio (argilla o acqua ferma) si allarga a sinistra e a
destra. Se entrambi i lati finiscono contro un muro la riga diventa acqua ferma e
la cella sopra (chi ha chiamato la ricorsione) può a sua volta allargarsi.
La profondità di ricorsione è al massimo dell'ordine dell'altezza della griglia.
"""
import re
import sys

from aoc import read_input

EXAMPLE = """x=495, y=2..7
y=7, x=495..501
x=501, y=3..7
x=498, y=2..4
x=506, y=1..2
x=498, y=10..13
x=504, y=10..13
y=13, x=498..504
"""

SPRING = (500, 0)
FLOWING = "|"
SETTLED = "~"


def parse(text):
    """Restituisce l'insieme delle celle (x, y) di argilla."""
    clay = set()
    for line in text.strip().splitlines():
        fixed_axis = line[0]
        fixed, start, end = map(int, re.findall(r"\d+", line))
        for value in range(start, end + 1):
            clay.add((fixed, value) if fixed_axis == "x" else (value, fixed))
    return clay


class Reservoir:
    def __init__(self, clay):
        self.clay = clay
        self.water = {}  # (x, y) -> FLOWING o SETTLED
        self.max_y = max(y for _, y in clay)

    def is_support(self, x, y):
        return (x, y) in self.clay or self.water.get((x, y)) == SETTLED

    def fall(self, x, y):
        """L'acqua arriva in (x, y). Restituisce True se la cella è sostenuta
        (argilla o acqua ferma), False se l'acqua da qui scorre via."""
        if y > self.max_y:
            return False
        if self.is_support(x, y):
            return True
        if (x, y) in self.water:  # acqua che scorre già: nulla da aggiungere
            return False
        self.water[(x, y)] = FLOWING
        if not self.fall(x, y + 1):
            return False
        left_wall = self.spread(x, y, -1)
        right_wall = self.spread(x, y, +1)
        if left_wall is None or right_wall is None:
            return False
        for wx in range(left_wall + 1, right_wall):
            self.water[(wx, y)] = SETTLED
        return True

    def spread(self, x, y, step):
        """Allarga l'acqua lungo la riga y nella direzione step.
        Restituisce la x del muro raggiunto, o None se l'acqua cade da un bordo."""
        while True:
            x += step
            if (x, y) in self.clay:
                return x
            self.water[(x, y)] = FLOWING
            if not self.fall(x, y + 1):
                return None


def simulate(clay):
    sys.setrecursionlimit(100_000)
    reservoir = Reservoir(clay)
    reservoir.fall(SPRING[0], SPRING[1] + 1)
    min_y = min(y for _, y in clay)
    # si contano solo le celle tra la y minima e massima dell'argilla
    return {pos: kind for pos, kind in reservoir.water.items() if pos[1] >= min_y}


def part1(clay):
    return len(simulate(clay))


def part2(clay):
    """Resta solo l'acqua ferma."""
    return sum(kind == SETTLED for kind in simulate(clay).values())


if __name__ == "__main__":
    assert part1(parse(EXAMPLE)) == 57
    assert part2(parse(EXAMPLE)) == 29
    data = parse(read_input(17, 2018))
    print("part1:", part1(data))
    print("part2:", part2(data))
